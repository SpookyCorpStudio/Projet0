# RISQUES — Ce qui peut casser ce système, et ce qui le tue à 12 mois

Établi le 2026-07-19. À relire à chaque bilan trimestriel.

## 1. Dépendances plateformes

| Plateforme | Risque principal | Gravité | Parade |
|---|---|---|---|
| itch.io | Délais de payout erratiques documentés en 2025 (7–30 j, parfois plus) ; petite équipe, incidents (crise de juillet 2025) | Moyenne | Demander les payouts régulièrement, ne jamais laisser gonfler le solde ; Fab + Gumroad en repli |
| Fab (Epic) | Saturation par contenu IA, pixel art marginal sur la plateforme | Faible | C'est un canal secondaire, pas le socle |
| TeePublic/Redbubble | Changements de frais unilatéraux (Redbubble a instauré 50 % de frais palier Standard en 2025) ; comptes fermés pour IA de masse ou fan-art | Moyenne | Deux plateformes en parallèle ; jamais de fan-art ; cadence modérée |
| Adobe Stock | Durcissement « similar content », modération 1–8 semaines, revenu/fichier en baisse | Moyenne | Freepik en parallèle ; qualité > volume |
| Freepik | Rémunération au pot commun (~0,05 $/dl), peut baisser sans préavis | Moyenne | Considérer comme complément, jamais comme socle |
| PayPal | Gel de compte (rare mais réel) = 4 plateformes bloquées d'un coup | Faible/forte | Retraits fréquents vers Revolut ; Payoneer configurable en secours sur itch.io/Adobe/Freepik |
| **Politiques IA** | Le vent tourne vite (Shutterstock a interdit, GameDev Market a banni, Displate filtre) | **Élevée** | Divulgation systématique (les scripts la forcent) ; garder une part de production 100 % manuelle (pixel art), qui reste vendable partout |

**Règle de survie transversale** : ne jamais dépendre d'une seule plateforme à plus de
50 % des revenus au-delà de M6. Le dashboard te le montre (répartition par source).

### Piste 4 (YouTube) — risques spécifiques

| Risque | Gravité | Parade |
|---|---|---|
| **Coût d'opportunité en temps** : 5-8 h/sem × 18-24 mois, 83-91 % d'échec sur 1 000 abonnés | **Élevée** | Jalons de décision M3/M6/M12 (ACTIONS phase 5) ; chaque vidéo sert les ventes d'assets même sans percée ; dégrader en timelapse plutôt qu'abandonner |
| **Piège de l'empire multi-chaînes faceless IA** : lancer 5-6 chaînes = dispersion sous le seuil de croissance (5-8 h ÷ 6 = 50-80 min/chaîne < 1 vidéo) ET profil exact supprimé par YouTube (16 plus grosses chaînes AI slop effacées en janvier 2026, 35 M abonnés, termination totale sans retour) | **Élevée** | UNE chaîne, 2-3 concepts en sondes ; chaîne #2 seulement après validation + cash pour déléguer ; jamais de pipeline 100 % IA dupliqué cross-chaînes |
| Politique « inauthentic content » (15/07/2025, clarifiée 13/07/2026) : pipeline IA sans décision éditoriale humaine démonétisé, voix IA monotone = marqueur de détection | Moyenne | Ton pixel art original = actif propriétaire, l'opposé du slop générique ; voix humaine ; IA en augmentation pilotée par un humain, jamais en remplacement |
| Stagnation de la niche (plafond ~335 K abonnés, Reece Geofroy à +0/mois) | Moyenne | Objectif = ventes, pas gloire YouTube ; ne pas surinvestir si les jalons ne tombent pas |
| YPP = revenu direct faible même au sommet (350-650 $/mois) | Faible (attendu) | Le revenu vient du funnel assets + offre récurrente, pas de l'AdSense — c'est prévu |
| Copyright/Content ID (musique, sprites tiers) | Moyenne | YouTube Audio Library only ; jamais de fan-art de licence (Nintendo…) en vidéo comme en POD |
| Enregistrer sur le matériel/temps de l'employeur | Faible/juridique | Tout hors temps de travail, matériel perso — même règle que les pistes 1-3 (§2) |

## 2. Risque juridique/employeur (le plus sérieux pour toi)

- Une activité **concurrente de ton employeur** = faute grave même sans clause
  (obligation de loyauté, confirmée par Cass. soc. 14/01/2026). Dev dans l'édition
  logicielle qui vend des **assets créatifs** : champ a priori disjoint, mais c'est
  à toi de le confirmer (ACTIONS.md phase 0).
- Ne jamais utiliser le matériel, le temps ou le code de l'employeur (art. L.113-9
  CPI : les logiciels créés dans le cadre des fonctions lui appartiennent).
  Tout se fait sur ta machine, hors temps de travail — documente-le (ce dépôt aide).
- Micro-entreprise **avant** la première vente, jamais après (travail dissimulé sinon).

## 3. Obligations fiscales et sociales (le prix de la durabilité)

| Obligation | Échéance | Coût/risque si oublié |
|---|---|---|
| Déclaration CA URSSAF (même à 0 €) | Trimestrielle | Pénalité ~58 €/déclaration manquante ; radiation après 8 trimestres à 0 déclarés — déclarer 0 explicitement |
| Cotisations | Sur chaque € encaissé : **25,6 %** (BNC) / 21,2 % (BIC service) | C'est déjà dans le dashboard (net estimé) |
| Impôt sur le revenu | Revenus micro ajoutés à ton salaire (abattement 34 % BNC), probablement tranche 30 % | Provisionner ~20 % du net en plus des cotisations |
| N° TVA intracom + autoliquidation | Dès le 1er échange B2B UE ; CA3 à déposer les mois où des commissions UE sont facturées | Le point le plus technique du dossier : +20 % de TVA sur les commissions des plateformes étrangères, non déductible en franchise. À faible volume c'est quelques €/mois — mais l'oubli répété = redressement. Si CA > ~300 €/mois, valider le circuit avec un comptable (1 consultation ~100 €, déductible… nulle part en micro, mais utile) |
| CFE | Exonérée année 1 ; ensuite **exonérée si CA ≤ 5 000 €**, sinon ~150–700 €/an selon commune | C'est LA charge fixe cachée : à intégrer au seuil de rentabilité dès que le CA décolle |
| DAC7 | Les plateformes transmettent au fisc identité + revenus (services : dès le 1er €) | Aucun si tout est déclaré — c'est précisément pourquoi tout est déclaré |
| Comptes à l'étranger | Payoneer/PayPal étrangers : case « comptes détenus à l'étranger » (formulaire 3916) dans la déclaration IR | Amende 1 500 €/compte non déclaré — 2 min à cocher |
| **Délégation en micro-entreprise** (piste 4 chaîne #2, piste 5) | Le CA reversé à un sous-traitant (monteur, voix, dev) compte à **100 %** dans le plafond de 83 600 € et n'est **PAS déductible** ; cotisations + TVA dus sur la totalité | La micro est le mauvais véhicule dès qu'on délègue beaucoup. Contrat écrit obligatoire + obligation de vigilance (sous-traitant déclaré). À 10 k€/mois → **EURL/SASU** pour déduire la sous-traitance. À valider avec un comptable avant de scaler. |

## 4. Points d'échec techniques

- **Perte d'accès à un compte** (email, 2FA) : chaque compte = un actif. Gestionnaire
  de mots de passe + 2FA + email dédié au projet. Un compte itch.io perdu = catalogue mort.
- **Perte des sources** : `production/` et `packs/` ne sont sur aucun cloud.
  Mettre en place une sauvegarde (clé USB ou cloud chiffré) — non fait à ce jour.
- **Windows/tâche planifiée** : la tâche `Projet0-Rapport-Hebdo` saute si le PC est
  éteint le dimanche 18h (elle rattrapera au prochain démarrage seulement si tu
  l'exécutes à la main : `outils/rapport_hebdo.ps1`).

## 5. Ce qui tue ce système à 12 mois si tu n'y touches plus

Scénario « j'arrête tout à M6 et je regarde » :

1. **Érosion, pas effondrement** : les catalogues publiés continuent de vendre,
   avec une décote constatée de ~20–50 %/an selon la plateforme (nouveaux contenus
   concurrents, algorithmes qui favorisent la fraîcheur). Un système à 150 €/mois
   abandonné vaut ~75–120 €/mois un an plus tard, puis continue de glisser.
2. **Les déclarations, elles, ne s'arrêtent pas** : URSSAF trimestrielle même à 0 €,
   IR annuel, CFE. L'abandon administratif coûte plus cher que l'abandon commercial.
   Si tu arrêtes vraiment : radier la micro (gratuit, en ligne) — 15 min qui évitent
   des pénalités.
3. **Un changement de CGU non lu** : plateforme qui exige une revalidation fiscale,
   un changement de payout, une nouvelle règle IA — sans réponse de ta part sous
   X semaines, les fonds sont gelés ou le compte suspendu. **Le minimum vital
   incompressible est ~30 min/mois** : lire les emails des plateformes et déclarer
   à l'URSSAF. En dessous, le système meurt en silence.
4. **Le pari plateforme** : à 12 mois, la probabilité qu'AU MOINS une des 6
   plateformes ait changé ses règles en ta défaveur est proche de 1. C'est le prix
   du modèle marketplace — la parade est la diversification déjà en place, pas
   l'espoir que rien ne bouge.

## 6. Le plafond réel de ce système

Version honnête, à jour de la révision du 2026-07-19 (détail chiffré dans
[CHEMIN-10K.md](CHEMIN-10K.md)) :

- **Pistes 1-3 seules** (2 h/sem) : plafond structurel dans les **centaines d'€/mois**.
- **+ Piste 4 qui tient ses jalons** (7-10 h/sem, 18-24 mois) : ouvre **800-2 000 €/mois**
  au bout de ~2 ans dans le meilleur cas (offre récurrente + sponsors), ce qui reste
  le haut de la niche pixel art.
- **10 000 €/mois** = top ~1 % des créateurs, 4-10 ans, aucun cas documenté à moins de
  10 h/semaine, et le passage au temps plein + société (sortie de micro à 83 600 €).
  Ce n'est pas atteignable en gardant ton emploi et tes contraintes actuelles.

Ce plan optimise « durable, légal, le plus passif possible tout en gardant une rampe
vers le haut ». Il ne peut pas optimiser « maximum » ET « quasi passif » en même temps :
ce sont deux objectifs contradictoires, et je préfère te le dire que te le cacher.
