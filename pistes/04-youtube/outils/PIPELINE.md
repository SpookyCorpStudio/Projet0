# Pipeline vidéo semi-automatisé (ffmpeg + TTS)

Chaîne d'outils pour produire une vidéo à partir d'un storyboard, en automatisant le
**mécanique** (montage, voix, sous-titres) et en gardant l'humain sur le **créatif**
(concept, script, pixel art, choix des plans). Testé le 2026-07-19 (ffmpeg 8.0.1).

## Flux

```
python nouvelle_video.py <slug>            # crée le projet + storyboard.json + assets/
#   → remplir storyboard.json (segments : visuel + texte) et déposer les PNG dans assets/
python gen_voix.py <slug> --voix <mode>    # narration → voix/seg_XXX.*
python assemble_video.py <slug>            # montage ffmpeg → sortie/<slug>.mp4
```

Un exemple complet et runnable est fourni : `videos/demo-pipeline/` (storyboard + 2 plans).
Lance `gen_voix.py demo-pipeline --voix silence` puis `assemble_video.py demo-pipeline`.

## storyboard.json

```json
{
  "titre": "...", "resolution": [1920,1080], "fps": 30, "musique": "assets/bg.mp3",
  "segments": [
    {"visuel": "assets/plan1.png", "texte": "Narration lue par la voix.",
     "sous_titre": "override facultatif du sous-titre affiché"}
  ]
}
```

## Fournisseurs de voix (`--voix`)

| Mode | Coût | Qualité | Usage |
|---|---|---|---|
| `silence` | 0 € | — | Tester l'assemblage sans dépenser (durée calibrée sur le texte) |
| `sapi` | 0 € | robotique | Voix Windows locale, hors-ligne — brouillons, timelapses |
| `elevenlabs` | payant (free tier limité) | réaliste | La voix "propre" de la version publiée (clé `ELEVENLABS_API_KEY`) |

fal.ai s'ajoute en copiant `gen_elevenlabs` et en adaptant l'URL (TODO laissé dans le code).
Démarrage à 0 € : `silence`/`sapi` pour tout roder, puis brancher ElevenLabs quand un
concept est validé et rapporte.

## Le garde-fou à ne jamais oublier : réalisme ≠ authenticité

Automatiser le montage et utiliser une voix réaliste est **légitime et conforme aux CGU
YouTube** (« IA en augmentation »). MAIS ce qui te protège de la démonétisation n'est PAS
la qualité de la voix ou du montage — c'est la **valeur créative originale** :
- ton **pixel art original** (actif propriétaire, l'opposé du stock générique) ;
- un **angle éditorial réel** (un point de vue, une personnalité, une info utile) ;
- **pas de template identique** répété de vidéo en vidéo.

Une voix ElevenLabs parfaite qui lit un script générique sur des plans assemblés en série
reste « inauthentic » aux yeux de YouTube. L'automatisation sert à **élever la qualité et
la régularité d'UNE chaîne**, pas à cracher du volume templaté (le volume templaté = le
profil supprimé en masse en janvier 2026). Voir [../PISTE.md](../PISTE.md) et
[../../../RISQUES.md](../../../RISQUES.md).
