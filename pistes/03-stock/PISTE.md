# Piste 3 — Stock illustration, pipeline assisté par IA (Freepik + Adobe Stock)

**Modèle** : produire par lots des illustrations/ressources graphiques (IA assistée,
déclarée) et les déposer sur les banques d'images. Redevance par téléchargement,
zéro support client, l'actif travaille seul. C'est la piste la plus automatisable
— et celle au plafond le plus bas : la traiter comme un labo d'automatisation
avec un budget temps strict.

## Canaux (vérifiés le 2026-07-19)

| Canal | Rémunération | IA | Payout | Notes |
|---|---|---|---|---|
| **Freepik** | ~0,04–0,07 $/téléchargement (50 % du pot abonnés, pondéré) | Acceptée, tag `_ai_generated` obligatoire | PayPal min 25 $, Payoneer, **SEPA min 25 $ → IBAN Revolut FR direct** | Modération ~48 h, volume rapide |
| **Adobe Stock** | 33 % (souvent ~0,25–0,33 $/téléchargement en abonnement) | Acceptée, case « Generative AI » obligatoire, soumettre en Illustration | PayPal/Payoneer/Skrill min 25 $ (1er payout : +45 j) | Modération 1–8 semaines (backlog 2026), rejets « similar content » durcis |

**Rejetés** : Shutterstock (IA externe interdite — soumission = strikes puis ban),
Dreamstime (seuil de paiement 100 $ : des années pour l'atteindre), Vecteezy (0,13 $/fichier
constaté — éventuel 3e canal plus tard, pas prioritaire).

## Production d'un lot

1. Générer/créer les images dans `lots/<lot>/` + `lot.json` (outil IA déclaré).
2. `python outils/gen_metadata.py init lots/<lot>` → `metadata.csv` à compléter
   (titres et mots-clés en anglais — c'est ce qui fait la visibilité).
3. `python outils/gen_metadata.py build lots/<lot>` → `adobe_stock.csv` (import CSV
   officiel), `freepik.csv`, checklist d'upload avec les cases IA à cocher.
4. Upload via les portails contributeurs (le CSV Adobe évite la ressaisie).

**Règles de survie** (sources officielles) :
- Toujours déclarer l'IA. Non-déclaration détectée = rejet, récidive = compte fermé.
- Jamais de style « à la manière de [artiste vivant] », de marque, de personnage,
  de visage réel. Personnes IA = fictives et déclarées comme telles.
- Qualité > volume brut : les lots quasi-dupliqués sont rejetés (« similar content »)
  et dégradent le compte. 20–40 images variées et propres par lot.
- Niches utiles (usage pro : fonds, textures, icônes, illustrations métier)
  plutôt que « joli » générique — 900 M+ d'assets chez Adobe, le générique est saturé.

## Honnêteté

- **[AMORÇAGE]** 6–8 h : comptes contributeurs, W-8BEN, 2 premiers lots (60–80 images).
  Puis ~2 h par lot (génération + tri + métadonnées).
- **[RÉGIME]** ~30 min/semaine en croisière (1 lot toutes les 2 semaines).
- **[PASSIF]** réel : maximal — une image acceptée rapporte sans aucune intervention.
- **Fourchettes** (retours contributeurs 2025-2026) : M3 : 0–10 €/mois (la modération
  Adobe mange 1–2 mois) · M6 : 5–50 €/mois (300–800 fichiers) · M12 : 20–150 €/mois
  bas, 200–400 €/mois haut (1 500–3 000 fichiers de qualité, niches).
  Les « 800 $/mois » des blogs datent d'avant la saturation : non représentatifs.
- **Risques spécifiques** : durcissement continu des politiques IA (le vent peut tourner,
  cf. Shutterstock) ; revenu par fichier en baisse tendancielle ; dépendance à 2 plateformes.
