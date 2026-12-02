"""Génère R408WEB/js/data.js et copie les images utilisées dans R408WEB/img.
Sources : modules_apk.json (extrait de l'APK Android 2021) + modules ajoutés depuis (lus écran par écran)."""
import json
import shutil
import sys
from pathlib import Path

apk = json.load(open(sys.argv[1], encoding="utf8"))
SRC = Path(sys.argv[2])
OUT = Path(sys.argv[3])

TITRES = {
    "AA": "Les amarrages, ancrages et auto-stabilité", "AC": "Les accès", "AO": "Affichages obligatoires",
    "C": "Les contreventements", "CA": "Calage et appuis", "DC": "Descente de charges",
    "DTE": "Les différents types d'échafaudages", "EPI": "Équipements de protection individuelle",
    "EPP": "Échelles - PIRL - PIR", "GC": "Les garde-corps", "MER": "Montage des échafaudages roulants",
    "MTE": "Montage des tours d'étaiement", "N": "Les nacelles", "PC": "Protections collectives",
    "PE": "Les planchers d'échafaudage", "PH": "Le port du harnais", "VEF": "Vérification des échafaudages fixes",
    "VER": "Vérification des échafaudages roulants", "VMS": "Vérification du matériel - Stockage",
}
ORDRE_TECH = ["DTE", "PE", "GC", "AC", "C", "CA", "AA", "DC", "EPP", "N", "MER", "MTE", "PC", "EPI", "PH", "VEF", "VER", "VMS", "AO"]

# Modules ajoutés après la version Android : (code, titre, icône, intro, fin, préfixe image question,
#  liste des questions (fenêtre WinDev, n° image, aide, nb réponses, bonne réponse))
def mod(code, titre, icone, intro, fin, qs):
    return {"code": code, "titre": titre, "groupe": "leg", "icone": icone, "intro": intro, "fin": fin, "questions": qs}


def q(fen, img, aide, rep, nb=3, verif=False):
    d = {"fen": fen, "img": img, "aide": aide, "bonne": rep, "nb": nb}
    if verif:
        d["verif"] = True
    return d


def serie(prefixe, n, aides, reps, fen=None, img=None, nb2=()):
    out = []
    for i in range(1, n + 1):
        f = (fen or (lambda k: f"FEN_{prefixe}{k}"))(i)
        im = (img or (lambda k: f"{prefixe}{k}.JPG"))(i)
        out.append(q(f, im, aides[i - 1], reps[i - 1], 2 if i in nb2 else 3))
    return out


LEG = []
LEG.append(mod("HDT", "Histoire des techniques", "homme livre1.png", "HDT0.JPG", "HDT8.JPG",
               serie("HDT", 7, [f"HDTA{i}.JPG" for i in range(1, 8)], "CCBABBA",
                     fen=lambda k: ["FEN_HDT2", "FEN_HDT2a", "FEN_HDT3", "FEN_HDT4", "FEN_HDT5", "FEN_HDT6", "FEN_HDT7"][k - 1],
                     nb2=(6,))))
LEG.append(mod("BR", "Bases réglementaires", "livre.png", "BR0.JPG", "BR15.JPG",
               serie("BR", 14, [f"BRA{i}.JPG" for i in range(1, 15)], "CBABCCACABCACB",
                     fen=lambda k: "FEN_BR4a" if k == 4 else f"FEN_BR{k}")))
LEG.append(mod("AE", "Acteurs externes", "reunion.png", "AE0.JPG", "AE14.JPG",
               serie("AE", 13, [f"AEAIDE{i}.JPG" for i in (1, 1, 3, 4, 5, 5, 7, 8, 9, 9, 9, 9, 13)], "ABAAACCBAACBB")))
AI_FEN = [f"FEN_AI{i}" for i in range(1, 21)] + ["FEN_AI21_1", "FEN_AI22", "FEN_AI23"]
LEG.append(mod("AI", "Acteurs internes", "homme chantier2.png", "AI0.JPG", "AI24.JPG",
               serie("AI", 23, [f"AIAIDE{i}.JPG" for i in (1, 1, 1, 4, 4, 6, 6, 6, 9, 9, 9, 9, 13, 13, 13, 16, 16, 18, 19, 20, 21, 22, 23)],
                     "ABBBBCBCABBCACBCCCBAACC", fen=lambda k: AI_FEN[k - 1], nb2=(20, 21))))
LEG.append(mod("OC", "Obligations constructeurs", "homme Rep.png", "OC0.JPG", "OC10.JPG",
               serie("OC", 9, [f"OCAIDE{i}.JPG" for i in (1, 1, 1, 2, 2, 2, 3, 3, 3)], "ABBCAACBB")))
LEG.append(mod("RJ", "Responsabilités juridiques", "HomJustice.png", "RJ0.JPG", "RJFIN.JPG",
               serie("RJ", 7, [f"RJAIDE{i}.JPG" for i in (1, 2, 2, 4, 5, 7, 7)], "ABCCCAB")))
LEG.append(mod("DL", "Dispositions légales", "homme de loi 1.png", "DL0.JPG", "DLFIN.JPG",
               serie("DL", 13, [f"{a}.JPG" if a else None for a in
                                ("DLAIDE1", "DLAIDE1", "DLAIDE2", "DLAIDE2", "DLAIDE3", "DLAIDE4", "DLAIDE5", "DLAIDE51",
                                 "DLAIDE51", "DLAIDE6", "DLAIDE6", "DLAIDE7", None)], "ACBBBCABACCAA", nb2=(13,))))
LEG.append(mod("AT", "Coût et conséquences des accidents du travail", "homme argent.png", "CCAT0.jpg", "CCAT10.JPG",
               serie("AT", 9, [f"CCATAIDE{i}.JPG" for i in (1, 2, 2, 3, 3, 3, 4, 5, 6)], "BABCCBABC", img=lambda k: f"CCAT{k}.JPG")))
LEG.append(mod("FR", "Les familles de risques", "homme equilibre1.png", "FR0.JPG", "FRFIN.JPG",
               serie("FR", 19, [f"FRAIDE{i}.JPG" for i in (1, 1, 1, 1, 1, 1, 2, 2, 2, 3, 3, 4, 4, 4, 5, 6, 7, 8, 8)],
                     "ACBBCCACAACCBABCCCC")))
for m in LEG:
    for qq in m["questions"]:
        if qq["fen"] == "FEN_AI22":
            qq["verif"] = True

LIGNES = [200, 282, 365]


def compact_leg(qq):
    nb = qq["nb"]
    lettres = "ABC"[:nb]
    bonne = lettres.index(qq["bonne"])
    d = {"f": qq["fen"], "i": qq["img"], "a": qq["aide"], "b": [[1000, y] for y in LIGNES[:nb]], "ok": bonne}
    if qq.get("verif"):
        d["v"] = 1
    return d


modules = []
for code in ORDRE_TECH:
    m = next(x for x in apk if x["code"] == code)
    qs = []
    for qq in m["questions"]:
        reps = qq["rep"]
        d = {"f": qq["fen"], "i": qq["img"], "a": qq["aide"], "b": [r["pos"] for r in reps],
             "ok": [k for k, r in enumerate(reps) if r["juste"]][0]}
        if qq["imgpos"] != [20, 50] or qq["imgtaille"] != [1220, 680]:
            d["ip"] = qq["imgpos"] + qq["imgtaille"]
        qs.append(d)
    modules.append({"code": code, "titre": TITRES[code], "groupe": "tech", "icone": m["icone"], "etats": m["etats"],
                    "intro": m["intro"], "fin": m["fin"], "questions": qs})
ETATS_LEG = {"homme livre1.png": 5, "livre.png": 1, "HomJustice.png": 1, "homme Rep.png": 1}
for m in LEG:
    modules.append({k: m[k] for k in ("code", "titre", "groupe", "icone", "intro", "fin")} |
                   {"etats": ETATS_LEG.get(m["icone"], 2)} |
                   {"questions": [compact_leg(x) for x in m["questions"]]})

# Vérification et copie des images
(OUT / "img").mkdir(parents=True, exist_ok=True)
lower = {p.name.lower(): p for p in SRC.iterdir() if p.is_file()}
UI = ["Demarrage.jpg", "Demarrage1.jpg", "AIDE.png", "Bretour.png", "VST01322.png", "Echdem.png",
      "FLS18820a.png", "FLS18820e.png", "Sans_titre-removebg-preview.png", "logoeducR408.png", "logoeducR408.ico"]
needed = set(UI)
for m in modules:
    needed |= {m["icone"], m["intro"], m["fin"]}
    for qq in m["questions"]:
        needed.add(qq["i"])
        if qq["a"]:
            needed.add(qq["a"])
manquants = []
renomme = {}
total = 0
for n in sorted(needed):
    p = lower.get(n.lower())
    if not p:
        manquants.append(n)
        continue
    cible = p.name.replace(" ", "_")
    renomme[n] = cible
    shutil.copy2(p, OUT / "img" / cible)
    total += p.stat().st_size


def ren(x):
    return renomme.get(x, x) if x else x


for m in modules:
    m["icone"], m["intro"], m["fin"] = ren(m["icone"]), ren(m["intro"]), ren(m["fin"])
    for qq in m["questions"]:
        qq["i"], qq["a"] = ren(qq["i"]), ren(qq["a"])
ui = {n: ren(n) for n in UI}

with open(OUT / "js" / "data.js", "w", encoding="utf8") as f:
    f.write("// Données de la formation R408 : généré par outils/build_web.py — voir MAINTENANCE.html\n")
    f.write("// Chaque question : f = fenêtre WinDev d'origine, i = image, a = aide, b = positions des boutons A/B/C\n")
    f.write("// (x, y dans un écran de 1280 x 800), ok = numéro de la bonne réponse (0 = A, 1 = B, 2 = C).\n")
    f.write("const UI = " + json.dumps(ui, ensure_ascii=False) + ";\n")
    f.write("const MODULES = [\n")
    for m in modules:
        head = {k: m[k] for k in ("code", "titre", "groupe", "icone", "etats", "intro", "fin")}
        f.write(" " + json.dumps(head, ensure_ascii=False)[:-1] + ', "questions": [\n')
        f.write(",\n".join("  " + json.dumps(x, ensure_ascii=False) for x in m["questions"]))
        f.write("\n ]},\n")
    f.write("];\n")

print("modules", len(modules), "questions", sum(len(m["questions"]) for m in modules))
print("images copiées", len(renomme), f"{total / 1e6:.1f} Mo", "manquantes:", manquants)
