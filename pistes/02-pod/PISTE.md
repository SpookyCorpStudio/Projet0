# Piste 2 — Print-on-demand pixel art (TeePublic + Redbubble)

**Modèle** : décliner les designs pixel art (souvent dérivés des assets de la piste 1)
en produits imprimés à la demande. La plateforme fabrique, expédie, gère 100 % du SAV
et des remboursements — zéro contact acheteur. Coût marginal quasi nul par design.

## Canaux (vérifiés le 2026-07-19)

| Canal | Rémunération | Payout | Notes |
|---|---|---|---|
| **TeePublic** | ~4 $/t-shirt plein tarif (2 $ en promo), sans frais de palier | PayPal **sans minimum** ou Payoneer, le 15 du mois | Meilleure marge nette débutant ; commencer ici |
| **Redbubble** | Marge 20 % défaut, MAIS palier « Standard » : **50 % de frais** sur les gains des nouveaux comptes | PayPal, min 10 € | Plus de trafic ; rentable seulement si passage en palier Premium (20 %) |

**Rejetés** : Society6 (candidatures fermées), Displate (IA filtrée, file d'approbation
engorgée, seuil 50 $), Amazon Merch (royalties organiques ~divisées par 2 au 01/06/2026 +
candidature incertaine — re-candidater plus tard si les pistes marchent).

## Production

1. Design source dans `designs/<nom>.png` (pixel art, fond transparent).
2. `python outils/export_pod.py designs/<nom>.png` → PNG 4500×5400 (t-shirt) et
   4600×4600 (carré/stickers) en agrandissement entier, pixels nets + aperçu.
3. Vérifier les dimensions demandées par la plateforme au moment de l'upload
   (elles changent — ajuster `PRESETS` dans le script si besoin).
4. Upload manuel (≈5 min/design/plateforme — l'upload automatisé viole les CGU des
   deux plateformes : ne pas le scripter).

**Ce qui vend en pixel art POD** : motifs de niche identitaire (métiers, hobbies,
rétro-gaming génériques), texte + sprite, palettes limitées lisibles en petit.
**Interdit absolu** : tout fan-art de licence (Nintendo, Pokémon…) — c'est du
copyright strike puis bannissement, donc revenu zéro. Vérifier chaque idée.

**Règle IA** : IA brute en masse = shadowban/fermeture constatés sur les deux plateformes.
Designs travaillés (ta patte + retouches réelles) uniquement ; cadence modérée
(qq designs/semaine, pas 50/jour).

## Honnêteté

- **[AMORÇAGE]** 8–10 h : comptes, profils, 10 premiers designs uploadés sur les deux
  plateformes. Puis ~30 min par design supplémentaire (export + 2 uploads + tags).
- **[RÉGIME]** ~30 min/semaine : 1–2 designs nouveaux. Peut tomber à zéro sans casser
  l'existant.
- **[PASSIF]** réel : un design publié vit sans toi. Le trafic est 100 % organique
  (recherche interne des plateformes) : lent mais gratuit.
- **Fourchettes** (retours réels 2025-2026) : M3 : 0–15 €/mois net · M6 : 5–40 €/mois
  (100+ designs) · M12 : 20–100 €/mois bas, 150–400 €/mois haut (200–300 designs de
  niche + palier Redbubble Premium). La majorité des comptes reste sous 50 €/mois.
- **Rôle dans le système** : plancher de revenu très passif et diversification —
  pas le moteur principal.
