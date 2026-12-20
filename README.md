# AI Media Production Pipeline

Case study of an end to end AI media system, Her Frequency, built with workflow automation and Python video rendering.

Live case study: https://mubashirqaddos.vercel.app/work/her-frequency-ai-media-system/

## Problem

Producing regular media content manually takes many repeated steps: research, script, voice, visuals, editing, thumbnail, metadata, upload and tracking.

## System

- Five n8n workflows coordinate production stages
- Gemini supports scriptwriting and metadata
- ElevenLabs generates voice
- Python and FFmpeg render Full HD video
- Thumbnails and titles are prepared for publishing
- Google Sheets dashboard tracks each production item
- Google Drive stores assets
- YouTube Data API uploads private videos through OAuth2 for review

## Architecture

```text
Topic queue
  -> script and metadata generation
  -> voice generation
  -> Python and FFmpeg video rendering
  -> thumbnail and quality check
  -> private YouTube upload
  -> dashboard status update
```

## This repository

Client assets, channel credentials, prompts and published media are not included. `demo/` contains synthetic pipeline state logic with tests, showing how each stage is tracked and failed items are held for review.

## Run the demo

```bash
python -m unittest discover -s demo -p "test_*.py"
```

## Built by

Mubashir Qaddos, AI Automation Engineer and AI Agents Developer.
Portfolio: https://mubashirqaddos.vercel.app
