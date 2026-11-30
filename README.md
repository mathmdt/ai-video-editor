# AI Video Editor

Outil de montage vidéo **non destructif** piloté par IA : on uploade une ou plusieurs vidéos, l'outil propose des coupes et rend la vidéo plus dynamique, **sans jamais modifier les fichiers sources**.

## Principe

L'IA ne touche pas aux pixels : elle écrit une **timeline** (`timeline.json`) qui référence les sources par timecode. Le rendu final est généré à la demande.

```
Vidéos sources (lecture seule)
        │
        ▼
1. Analyse ──► carte de chaque vidéo
   • WhisperX       : transcription + timing mot par mot
   • auto-editor    : silences / temps morts
   • PySceneDetect  : changements de plan
        │
        ▼
2. Décision (LLM) ──► timeline.json
        │
        ▼
3. Aperçu + retouches dans l'interface
        │
        ▼
4. Rendu ──► MP4 (FFmpeg) ou projet Premiere / DaVinci / Final Cut
```

## Effets de « dynamisation » visés

- Suppression des silences et hésitations (« euh »)
- Jump cuts rythmés
- Zooms alternés (punch-in) sur les phrases clés
- Accélération des passages lents
- Sous-titres animés mot par mot
- Assemblage des meilleurs passages de plusieurs vidéos

## Structure

```
app/      interface (Gradio)
engine/   analyse, décision, rendu
tests/
```

## Briques open source utilisées

| Rôle | Projet |
|---|---|
| Coupe des silences, export NLE | [auto-editor](https://github.com/WyattBlue/auto-editor) |
| Transcription mot par mot | [WhisperX](https://github.com/m-bain/whisperX) |
| Détection de plans | [PySceneDetect](https://github.com/Breakthrough/PySceneDetect) |
| Rendu | [FFmpeg](https://ffmpeg.org) |

## Installation

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
# FFmpeg doit être installé sur la machine
```

## Statut

🚧 Squelette initial — MVP en cours.
