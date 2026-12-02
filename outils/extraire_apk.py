"""Extraction structurée des fenêtres WinDev Mobile depuis classes.dex.
Suivi simple des registres pour retrouver les arguments des appels.
Sortie JSON : {fenetre: {fond, champs:{nom:{type,libelle,x,y,w,h,image,visible,clic:[...]}}}}"""
import json
import re
import struct
import sys
from pathlib import Path

b = Path(sys.argv[1]).read_bytes()


def u32(o):
    return struct.unpack_from("<I", b, o)[0]


def u16(o):
    return struct.unpack_from("<H", b, o)[0]


def uleb(o):
    r = s = 0
    while True:
        x = b[o]
        o += 1
        r |= (x & 0x7F) << s
        s += 7
        if x < 0x80:
            return r, o


(ss, so, ts, to, ps, po, fs, fo, ms, mo, cs, co_) = struct.unpack_from("<12I", b, 0x38)


def mutf8(o):
    n, o = uleb(o)
    e = b.index(b"\0", o)
    return b[o:e].decode("utf-8", "replace")


strings = [mutf8(u32(so + 4 * i)) for i in range(ss)]
types = [strings[u32(to + 4 * i)] for i in range(ts)]


def short(t):
    return t.strip("L;").split("/")[-1]


fields = []
for i in range(fs):
    c, t, n = struct.unpack_from("<HHI", b, fo + 8 * i)
    fields.append(strings[n])
methods = []
for i in range(ms):
    c, p, n = struct.unpack_from("<HHI", b, mo + 8 * i)
    methods.append((short(types[c]), strings[n]))

L = [1] * 256
for o in [0x02, 0x05, 0x08, 0x13, 0x15, 0x16, 0x19, 0x1A, 0x1C, 0x1F, 0x20, 0x22, 0x23, 0x29,
          0x2D, 0x2E, 0x2F, 0x30, 0x31] + list(range(0x32, 0x3E)) + list(range(0x44, 0x6E)) + \
        list(range(0x90, 0xB0)) + list(range(0xD0, 0xE3)):
    L[o] = 2
for o in [0x03, 0x06, 0x09, 0x14, 0x17, 0x1B, 0x24, 0x25, 0x26, 0x2A, 0x2B, 0x2C] + \
        list(range(0x6E, 0x73)) + list(range(0x74, 0x79)) + [0xFC, 0xFD, 0xFE, 0xFF]:
    L[o] = 3
L[0x18] = 5
L[0xFA] = 4
L[0xFB] = 4


def run(off, size):
    """Renvoie la liste des appels (classe, méthode, [args]) avec les valeurs connues."""
    R = {}
    calls = []
    last = None
    end = off + size * 2
    p = off
    while p < end:
        w = u16(p)
        op = w & 0xFF
        if op == 0 and w != 0:
            if w == 0x0100:
                ln = u16(p + 2) * 2 + 4
            elif w == 0x0200:
                ln = u16(p + 2) * 4 + 2
            elif w == 0x0300:
                ln = (u32(p + 4) * u16(p + 2) + 1) // 2 + 4
            else:
                ln = 1
            p += ln * 2
            continue
        A4, B4, AA = (w >> 8) & 0xF, w >> 12, w >> 8
        if op == 0x12:
            R[A4] = ((B4 ^ 8) - 8)
        elif op == 0x13:
            R[AA] = struct.unpack_from("<h", b, p + 2)[0]
        elif op == 0x14:
            R[AA] = struct.unpack_from("<i", b, p + 2)[0]
        elif op == 0x15:
            R[AA] = struct.unpack_from("<h", b, p + 2)[0] << 16
        elif op == 0x1A:
            R[AA] = ("s", strings[u16(p + 2)])
        elif op == 0x1B:
            R[AA] = ("s", strings[u32(p + 2)])
        elif op in (0x01, 0x04, 0x07):
            R[A4] = R.get(B4)
        elif op in (0x02, 0x05, 0x08):
            R[AA] = R.get(u16(p + 2))
        elif op in (0x0A, 0x0B, 0x0C):
            R[AA] = ("r", last)
        elif 0x60 <= op <= 0x66:  # sget
            R[AA] = ("f", fields[u16(p + 2)])
        elif 0x52 <= op <= 0x58:  # iget
            R[A4] = ("f", fields[u16(p + 2)])
        elif op == 0x22:
            R[AA] = ("new", short(types[u16(p + 2)]))
        elif 0x6E <= op <= 0x72:
            cnt = B4
            w2 = u16(p + 4)
            regs = [w2 & 0xF, (w2 >> 4) & 0xF, (w2 >> 8) & 0xF, w2 >> 12, A4][:cnt]
            m = methods[u16(p + 2)]
            calls.append((m[0], m[1], [R.get(r) for r in regs]))
            last = m
        elif 0x74 <= op <= 0x78:
            cnt = AA
            c0 = u16(p + 4)
            m = methods[u16(p + 2)]
            calls.append((m[0], m[1], [R.get(c0 + i) for i in range(cnt)]))
            last = m
        p += L[op] * 2
    return calls


def val(a):
    if isinstance(a, tuple):
        if a[0] == "s":
            return a[1]
        return a[0] + ":" + str(a[1])
    return a


out = {}
for ci in range(cs):
    co = co_ + 32 * ci
    cls = short(types[u32(co)])
    parts = cls.split("$")
    if not parts[0].startswith("GWDF") or not parts[-1].startswith("GWD") and len(parts) > 1:
        continue
    fen = parts[0][4:]
    champ = parts[-1][3:] if len(parts) > 1 else "_FENETRE_"
    data = u32(co + 24)
    if not data:
        continue
    p = data
    sf, p = uleb(p)
    inf, p = uleb(p)
    dm, p = uleb(p)
    vm, p = uleb(p)
    for _ in range(sf + inf):
        _, p = uleb(p)
        _, p = uleb(p)
    info = out.setdefault(fen, {}).setdefault(champ, {})
    idx = 0
    for k in range(dm + vm):
        if k == dm:
            idx = 0
        d, p = uleb(p)
        idx += d
        _, p = uleb(p)
        code, p = uleb(p)
        if not code:
            continue
        mname = methods[idx][1]
        calls = run(code + 16, u32(code + 12))
        if mname == "initialiserObjet":
            for c, meth, args in calls:
                a = [val(x) for x in args[1:]]
                if meth == "setNom":
                    info["nom"] = a[0]
                elif meth == "setLibelle":
                    info["libelle"] = a[0]
                elif meth == "setTitre":
                    info["titre"] = a[0]
                elif meth == "setPositionInitiale":
                    info["pos"] = a
                elif meth == "setTailleInitiale":
                    info["taille"] = a
                elif meth in ("setValeurInitiale", "setImageFond", "setImage", "setImageFondEtat"):
                    if a and isinstance(a[0], str) and re.search(r"\.(jpe?g|png|gif|avi|mp4)", a[0], re.I):
                        info.setdefault("images", []).append([meth, a[0].split("\\")[-1]])
                elif meth == "setVisibleInitial":
                    info["visible"] = a[0] if a else None
                info["classe"] = c
        elif mname not in ("<init>", "activerEcoute"):
            ev = []
            for c, meth, args in calls:
                a = [val(x) for x in args]
                if meth in ("ouvreSoeur", "ouvreFille", "ouvre", "ferme", "utiliser", "fermeFenetre", "ouvrePopup") or \
                        meth in ("opPlus", "setValeur", "setProp", "executeActionPredefinie", "opEgal", "opInc"):
                    ev.append([meth] + [x for x in a if x is not None and not (isinstance(x, str) and x.startswith("f:ms_Project"))])
                elif not meth.startswith(("get", "<init>", "clicSur", "appelPCode")):
                    ev.append([meth] + a[:3])
            info.setdefault("evts", {})[mname] = ev
json.dump(out, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(out), "fenêtres")
