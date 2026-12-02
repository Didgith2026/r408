"""Dessine img/Suivant.png : bouton rond vert « Suivant » (2 états côte à côte : normal, enfoncé),
dans le style des boutons « Retour » et « Besoin d'aide » du logiciel."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

T = 400  # taille d'un état (dessiné en grand puis réduit pour un rendu lisse)


def etat(fonce):
    im = Image.new("RGBA", (T, T), (0, 0, 0, 0))
    # ombre portée
    ombre = Image.new("RGBA", (T, T), (0, 0, 0, 0))
    ImageDraw.Draw(ombre).ellipse([40, 60, T - 30, T - 10], fill=(0, 0, 0, 110))
    im.alpha_composite(ombre.filter(ImageFilter.GaussianBlur(14)))
    # sphère : dégradé radial du vert clair (haut-gauche) au vert foncé
    c = [(140, 220, 70), (40, 140, 20)] if not fonce else [(95, 170, 45), (25, 95, 10)]
    sphere = Image.new("RGBA", (T, T), (0, 0, 0, 0))
    d = ImageDraw.Draw(sphere)
    for k in range(160, 0, -1):
        t = k / 160
        col = tuple(int(c[0][i] * (1 - t) + c[1][i] * t) for i in range(3)) + (255,)
        r = 175 * t
        cx, cy = 190 - 40 * (1 - t), 185 - 45 * (1 - t)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
    masque = Image.new("L", (T, T), 0)
    ImageDraw.Draw(masque).ellipse([15, 10, 365, 360], fill=255)
    im.paste(sphere, (0, 0), masque)
    # reflet
    reflet = Image.new("RGBA", (T, T), (0, 0, 0, 0))
    ImageDraw.Draw(reflet).ellipse([75, 30, 300, 150], fill=(255, 255, 255, 120 if not fonce else 70))
    im.alpha_composite(reflet.filter(ImageFilter.GaussianBlur(6)))
    d = ImageDraw.Draw(im)
    # flèche
    fleche = [(110, 120), (195, 120), (195, 75), (275, 155), (195, 235), (195, 190), (110, 190)]
    d.polygon([(x + 4, y + 5) for x, y in fleche], fill=(0, 60, 0, 120))
    d.polygon(fleche, fill=(255, 255, 255, 255), outline=(20, 80, 10, 255))
    # texte
    try:
        police = ImageFont.truetype("arialbd.ttf", 58)
    except OSError:
        police = ImageFont.load_default()
    txt = "Suivant"
    w = d.textlength(txt, font=police)
    d.text(((380 - w) / 2, 245), txt, font=police, fill=(10, 10, 10, 255))
    return im


bande = Image.new("RGBA", (2 * T, T), (0, 0, 0, 0))
bande.paste(etat(False), (0, 0))
bande.paste(etat(True), (T, 0))
bande = bande.resize((400, 200), Image.LANCZOS)
sortie = Path(sys.argv[1] if len(sys.argv) > 1 else "img/Suivant.png")
bande.save(sortie)
print("écrit", sortie)
