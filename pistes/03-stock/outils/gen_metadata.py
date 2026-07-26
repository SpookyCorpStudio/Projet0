#!/usr/bin/env python3
"""Prépare les métadonnées d'un lot d'images pour Adobe Stock (CSV officiel) et Freepik.

Deux étapes :
    python gen_metadata.py init ..\\lots\\mon-lot
        → crée metadata.csv (une ligne par image, à compléter : titre, mots-clés, catégorie)
    python gen_metadata.py build ..\\lots\\mon-lot
        → valide et génère adobe_stock.csv + freepik.csv + CHECKLIST-UPLOAD.txt

Le lot doit contenir un fichier lot.json :
{
  "ia_generatif": true,
  "outil_ia": "nom de l'outil",
  "mots_cles_communs": ["pixel art", "game asset", "8-bit"]
}

Règles validées au build (exigences Adobe Stock) :
  - titre ≤ 200 caractères, en anglais
  - 5 à 49 mots-clés au total, les plus importants en premier
  - catégorie = numéro Adobe (1-21), ex. 8 = Graphic Resources
"""
import csv
import json
import sys
from datetime import date
from pathlib import Path

EXTENSIONS = {".jpg", ".jpeg", ".png"}

CHECKLIST = """CHECKLIST UPLOAD — lot {lot}  (générée le {jour})

Adobe Stock (contributor.stock.adobe.com)
[ ] Uploader les images puis importer adobe_stock.csv (Upload > CSV)
[ ] Si ia_generatif=true : cocher "Created using generative AI tools" sur CHAQUE image
    + les personnes/biens représentés sont fictifs → cocher la case dédiée
[ ] Soumettre en "Illustration" (sauf rendu photoréaliste)
[ ] Noter la date de soumission (modération : 1 à 8 semaines constatées en 2026)

Freepik (contributor.freepik.com)
[ ] Uploader les images (accepte le batch)
[ ] Si ia_generatif=true : tag '_ai_generated' OBLIGATOIRE + déclarer l'outil : {outil}
[ ] Reporter titres/mots-clés depuis freepik.csv

Rappels
[ ] Jamais de contenu imitant une marque, un personnage ou un style d'artiste nommé
[ ] Pas de visages réels sans autorisation ; personnes IA = fictives et déclarées
"""


def images_du_lot(lot):
    return sorted(p for p in lot.iterdir() if p.suffix.lower() in EXTENSIONS)


def cmd_init(lot):
    dest = lot / "metadata.csv"
    if dest.exists():
        sys.exit(f"{dest} existe déjà — supprime-le pour repartir de zéro.")
    imgs = images_du_lot(lot)
    if not imgs:
        sys.exit(f"Aucune image ({', '.join(EXTENSIONS)}) dans {lot}")
    with open(dest, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["fichier", "titre_en", "mots_cles_specifiques", "categorie_adobe"])
        for p in imgs:
            w.writerow([p.name, "", "", "8"])
    print(f"OK : {dest} créé ({len(imgs)} images). Complète titre_en et mots_cles_specifiques")
    print("(mots-clés séparés par des ';', les plus importants d'abord).")


def cmd_build(lot):
    meta = json.loads((lot / "lot.json").read_text(encoding="utf-8-sig"))
    communs = meta.get("mots_cles_communs", [])
    lignes, erreurs = [], []
    with open(lot / "metadata.csv", newline="", encoding="utf-8-sig") as f:
        for i, ligne in enumerate(csv.DictReader(f), start=2):
            fichier, titre = ligne["fichier"], ligne["titre_en"].strip()
            specifiques = [m.strip() for m in ligne["mots_cles_specifiques"].split(";") if m.strip()]
            mots = list(dict.fromkeys(specifiques + communs))  # dédoublonné, ordre conservé
            if not (lot / fichier).exists():
                erreurs.append(f"l.{i}: fichier absent {fichier}")
            if not titre:
                erreurs.append(f"l.{i}: titre vide")
            elif len(titre) > 200:
                erreurs.append(f"l.{i}: titre > 200 caractères")
            if not 5 <= len(mots) <= 49:
                erreurs.append(f"l.{i}: {len(mots)} mots-clés (5 à 49 requis)")
            lignes.append((fichier, titre, mots, ligne.get("categorie_adobe", "8").strip()))
    if erreurs:
        sys.exit("ERREURS :\n  " + "\n  ".join(erreurs))

    with open(lot / "adobe_stock.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Filename", "Title", "Keywords", "Category", "Releases"])
        for fichier, titre, mots, cat in lignes:
            w.writerow([fichier, titre, ", ".join(mots), cat, ""])

    with open(lot / "freepik.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["filename", "title", "keywords"])
        for fichier, titre, mots, _ in lignes:
            w.writerow([fichier, titre, ", ".join(mots)])

    (lot / "CHECKLIST-UPLOAD.txt").write_text(
        CHECKLIST.format(lot=lot.name, jour=date.today().isoformat(),
                         outil=meta.get("outil_ia", "(aucun)")),
        encoding="utf-8",
    )
    print(f"OK : {len(lignes)} images validées")
    print(f"  {lot / 'adobe_stock.csv'}\n  {lot / 'freepik.csv'}\n  {lot / 'CHECKLIST-UPLOAD.txt'}")


def main():
    if len(sys.argv) != 3 or sys.argv[1] not in ("init", "build"):
        sys.exit(__doc__)
    lot = Path(sys.argv[2]).resolve()
    if not lot.is_dir():
        sys.exit(f"Dossier introuvable : {lot}")
    (cmd_init if sys.argv[1] == "init" else cmd_build)(lot)


if __name__ == "__main__":
    main()
