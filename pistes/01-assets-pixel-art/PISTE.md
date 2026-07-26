# Piste 1 — Packs d'assets pixel art (itch.io → Fab)

**Modèle** : créer des packs d'assets pour développeurs de jeux (tilesets, sprites,
items, UI), vendus sur des marketplaces qui gèrent paiement, TVA et remboursements.
Chaque pack est un actif : créé une fois, vendu indéfiniment.

## Canaux (vérifiés le 2026-07-19)

| Canal | Part vendeur | Support acheteur | Payout | Quand |
|---|---|---|---|---|
| itch.io mode **« Collected by itch.io »** | ~90 % (part itch.io réglable, défaut 10 %) − frais paiement | itch.io (merchant of record, TVA UE incluse) | PayPal/Payoneer, min 5 $, demande manuelle | Dès le SIRET |
| Fab.com (Epic) | 88 % | Epic (cycle de remboursement complet) | Via Trolley, min 100 $ | Après micro-entreprise (vérification « trader » DSA) |
| Unity Asset Store *(optionnel)* | 70 % | ⚠️ partiel : l'acheteur te contacte d'abord | PayPal mensuel | Seulement si tu acceptes de rares emails |

**Interdits/rejetés** : GameDev Market (IA générative bannie depuis 08/2025, faible trafic),
mode itch.io « Direct to you » (tu deviendrais merchant of record : TVA + litiges à ta charge).

## Production d'un pack

1. Créer `packs/<slug>/sprites/` + `pack.json` (modèle dans `outils/build_pack.py`).
2. Sprites PNG résolution native, palette cohérente, nommage `categorie_nom.png`.
3. `python outils/build_pack.py packs/<slug>` → zip de vente (1x/2x/4x + licence),
   couverture, checklist de publication pré-remplie.
4. Suivre `dist/CHECKLIST-PUBLICATION.txt` (inclut la divulgation IA obligatoire d'itch.io :
   assets IA non tagués = désindexés).

**Spécifications qui vendent** (consensus des retours de vendeurs) : thème cohérent et
cherchable (« dungeon », « farm », « UI RPG »), 30+ éléments par pack, GIF animé sur la page,
prix 2,99–9,99 $ au départ, licence claire (générée automatiquement).

**Stratégie catalogue** : 1 pack gratuit permanent (acquisition : il draine followers et
collections vers les packs payants) + 1 pack payant/mois. Les packs d'une même série se
vendent mutuellement.

## Découverte (le point faible à traiter)

itch.io n'apporte quasi aucun trafic organique aux assets. Le trafic vient de :
- posts réguliers (1/semaine, 20 min) : capture/GIF d'un asset sur X et/ou TikTok/Shorts
  avec lien — la vitrine n'a PAS besoin d'être monétisée elle-même ;
- le pack gratuit (les créateurs le référencent dans leurs jeux/devlogs) ;
- à M3+ : cross-post Fab pour capter la recherche interne d'Epic.

## Honnêteté

- **[AMORÇAGE]** 30–40 h avant la première mise en vente : 2 packs (dont le gratuit),
  comptes, pages soignées. Puis ~8–10 h par pack supplémentaire.
- **[RÉGIME]** ~1 h/semaine : 1 post vitrine + réponses aux commentaires publics (pas du
  support : des commentaires itch.io, tu peux les ignorer sans conséquence).
- **[PASSIF]** réel : un pack publié se vend seul, mais à bas bruit. La croissance vient
  du catalogue (8–12 packs = le seuil constaté où la longue traîne devient visible).
- **Fourchettes** (retours réels de vendeurs, biais de survivant probable) :
  M3 : 0–30 €/mois · M6 : 20–100 €/mois · M12 (8+ packs) : 100–500 €/mois.
  La médiane des packs isolés sans promotion est proche de zéro.
- **Risques spécifiques** : délais de payout itch.io instables documentés en 2025
  (7–30 jours, parfois plus) ; interview fiscale obligatoire (W-8BEN, sinon retenue US 30 %).
