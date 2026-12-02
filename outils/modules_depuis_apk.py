"""Construit la liste des modules et questions à partir de fen.json (extrait de l'APK)."""
import json
import re
import sys

d = json.load(open(sys.argv[1], encoding="utf8"))


def opens(champ):
    for ev in champ.get("evts", {}).values():
        for e in ev:
            if e[0] in ("ouvreSoeur", "ouvreFille", "ouvre") and len(e) > 1 and str(e[1]).startswith("f:mWD_"):
                return e[1][6:]
    return None


def bg(fen):
    best = None
    for c in d[fen].values():
        if c.get("classe") == "WDChampImage" and c.get("taille") and c["taille"][0] >= 1000:
            imgs = c.get("images")
            if imgs:
                best = (imgs[0][1], c["pos"], c["taille"])
    return best


modules = []
choix = d["FEN_CHOIX"]
for nom, c in choix.items():
    if not nom.startswith("BT_"):
        continue
    code = nom[3:]
    intro = opens(c)
    if not intro or intro not in d:
        continue
    lib = next((v.get("libelle", "") for k, v in choix.items() if k.startswith("Lb_") and v.get("pos") and c.get("pos")
                and abs(v["pos"][0] - c["pos"][0]) < 10 and 90 < v["pos"][1] - c["pos"][1] < 125), "")
    first = opens(d[intro]["BT_GO"])
    qs = []
    fen = first
    seen = set()
    while fen and fen in d and not fen.endswith("FIN") and fen not in seen:
        seen.add(fen)
        w = d[fen]
        q = {"fen": fen, "img": None, "rep": [], "aide": None}
        b = bg(fen)
        q["img"], q["imgpos"], q["imgtaille"] = b if b else (None, None, None)
        for k, c2 in w.items():
            if c2.get("classe") == "WDBouton" and re.fullmatch(r"BT_[A-F]", k):
                ev = c2.get("evts", {}).get("clicSurBoutonGauche", [])
                juste = any(e[0] == "opPlus" and "vWD_RepBvert" in str(e) for e in ev)
                q["rep"].append({"btn": k, "lettre": c2.get("libelle"), "pos": c2.get("pos"), "taille": c2.get("taille"), "juste": juste})
        if "BT_AIDE" in w:
            af = opens(w["BT_AIDE"])
            if af and af in d:
                q["aide"] = bg(af)[0] if bg(af) else None
                q["aidefen"] = af
        q["rep"].sort(key=lambda r: (r["pos"][1], r["pos"][0]))
        qs.append(q)
        fen = opens(w.get("BT_S", {}))
    fin = fen
    etats = re.search(r"\?E(\d)", c["images"][0][1])
    modules.append({"code": code, "titre": lib.strip(), "icone": c["images"][0][1].split("?")[0],
                    "etats": int(etats.group(1)) if etats else 1, "volet": None,
                    "pos": c.get("pos"), "intro": bg(intro)[0], "fin": bg(fin)[0] if fin in d and bg(fin) else None,
                    "questions": qs})

json.dump(modules, open(sys.argv[2], "w", encoding="utf8"), ensure_ascii=False, indent=1)
for m in modules:
    nj = [sum(r["juste"] for r in q["rep"]) for q in m["questions"]]
    print(f"{m['code']:5} {len(m['questions']):3}q intro={m['intro']} fin={m['fin']} '{m['titre']}'",
          "ANOMALIE justes:" + str(nj) if any(n != 1 for n in nj) else "")
    for q in m["questions"]:
        lettres = [r["lettre"] for r in q["rep"]]
        if lettres != sorted(lettres) or not q["img"] or not q["aide"]:
            print("    ", q["fen"], q["img"], lettres, "aide=", q["aide"])
