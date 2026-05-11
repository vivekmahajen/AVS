# AVS — Automated Video Scripts

Daily faceless video script generator for an eldercare education channel.

## What it does

Runs once per day and generates a complete script package based on a weekly content rotation:

| Day | Content Type |
|---|---|
| Monday | Practical tip (caregiving, home safety, daily routines) |
| Tuesday | Health stat or research finding |
| Wednesday | Legal or financial guidance |
| Thursday | Emotional wellness |
| Friday | New development or innovation |
| Saturday | Family communication tip |
| Sunday | Inspirational story or myth-busting |

Each output includes:
- Video title
- Hook (0–5 seconds)
- Full voiceover script (45–75 seconds)
- On-screen text overlays with timecodes
- B-roll visual directions
- Voiceover notes (tone, pace, emphasis words)
- Hashtags and SEO description
- Thumbnail concept

## Setup

```bash
pip install -r requirements.txt
export ANTHROPIC_API_KEY=your_key_here
```

## Usage

```bash
# Generate today's script
python generate_script.py

# Generate for a specific day (0=Monday ... 6=Sunday)
python generate_script.py --day 2

# Save output to a markdown file
python generate_script.py --save

# Generate the full week at once
python generate_script.py --week
```

## Output

Scripts are printed to stdout by default. With `--save`, they are written to `output/YYYY-MM-DD.md`.

## Pre-generated examples

See the `scripts/` directory for one ready-to-use example script per content type.

## Requirements

- Python 3.9+
- Anthropic API key (Claude)
