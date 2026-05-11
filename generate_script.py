#!/usr/bin/env python3
"""
AVS — Automated Video Scripts
Generates daily eldercare education video script packages via Claude API.
"""

import anthropic
import argparse
import os
import sys
from datetime import date, datetime
from pathlib import Path


CONTENT_ROTATION = {
    0: ("Monday",    "Practical tip (caregiving, home safety, daily routines)"),
    1: ("Tuesday",   "Health stat or research finding (nutrition, medication, exercise)"),
    2: ("Wednesday", "Legal or financial guidance (Medicare, POA, estate basics)"),
    3: ("Thursday",  "Emotional wellness (caregiver burnout, grief, connection)"),
    4: ("Friday",    "New development or innovation (assistive tech, policy change, care models)"),
    5: ("Saturday",  "Family communication tip (how to talk to aging parents, siblings)"),
    6: ("Sunday",    "Inspirational story format or myth-busting segment"),
}


SYSTEM_PROMPT = """You are an eldercare content strategist and video scriptwriter.
You generate complete faceless video script packages for an eldercare education channel.
Your tone is always: authoritative but warm, never fear-mongering.
Target audience: adult children aged 40–65 caring for aging parents.
Never show faces — all content works with stock footage and text overlays.
Always cite a real, credible source (AARP, CDC, NIH, AgingCare, Genworth, etc.)."""


def build_prompt(day_name: str, content_type: str, today: str) -> str:
    return f"""Generate a complete faceless video script package for an eldercare education channel.

TODAY'S DATE: {today}
DAY: {day_name}
CONTENT TYPE: {content_type}

OUTPUT FORMAT — include all sections below:

## VIDEO TITLE
A compelling, curiosity-driven title under 60 characters. No clickbait.

## HOOK (0–5 seconds)
One powerful opening stat, question, or statement. Must stop scrolling instantly.

## MAIN SCRIPT (30–90 seconds at 130 words/min speaking pace)
Written in clear, warm, plain English. No jargon. Short sentences. Natural pauses marked
with [PAUSE]. Structure as 3 tight points or a single narrative arc.

## ON-SCREEN TEXT OVERLAYS
List 5–8 text cards to display over B-roll footage. Format: "TIME: TEXT". Each under 10 words.

## B-ROLL VISUAL DIRECTIONS
Describe 6–10 short stock video clips (5–10 seconds each). Be specific:
"elderly woman doing light stretching in a bright living room" not "old person exercising".
All clips must work without showing any faces.

## VOICEOVER NOTES
Tone: [warm/urgent/conversational/educational]
Pace: [slow/medium/brisk]
Emphasis words: list 4–6 words to stress during recording

## HASHTAGS & SEO DESCRIPTION
5 hashtags + a 150-character YouTube/TikTok description with primary keyword.

## THUMBNAIL CONCEPT
Describe a bold, high-contrast thumbnail. Include text overlay suggestion (under 6 words)
and background visual. No faces.

RULES:
- Script must feel fresh — choose a specific topic within the content type that is timely
- Cite a real, credible source in the script body
- Tone: authoritative but warm, never fear-mongering
- Aim for 45–75 second final video length
- No faces anywhere — stock footage + text overlays only
"""


def generate_script(day_index: int, today: date) -> str:
    day_name, content_type = CONTENT_ROTATION[day_index]
    today_str = today.strftime("%B %d, %Y")

    client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])

    print(f"Generating {day_name} script ({content_type})...", file=sys.stderr)

    message = client.messages.create(
        model="claude-opus-4-7",
        max_tokens=2048,
        system=SYSTEM_PROMPT,
        messages=[
            {"role": "user", "content": build_prompt(day_name, content_type, today_str)}
        ],
    )

    header = (
        f"# Eldercare Video Script Package\n"
        f"**Date:** {today_str} | **Day:** {day_name} | **Type:** {content_type}\n\n"
        f"---\n\n"
    )
    return header + message.content[0].text


def save_script(content: str, today: date) -> Path:
    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)
    path = output_dir / f"{today.isoformat()}.md"
    path.write_text(content, encoding="utf-8")
    print(f"Saved to {path}", file=sys.stderr)
    return path


def main():
    parser = argparse.ArgumentParser(description="Generate eldercare video scripts via Claude API.")
    parser.add_argument(
        "--day",
        type=int,
        choices=range(7),
        metavar="0-6",
        help="Day index to generate (0=Monday, 6=Sunday). Defaults to today.",
    )
    parser.add_argument(
        "--save",
        action="store_true",
        help="Save output to output/YYYY-MM-DD.md instead of printing.",
    )
    parser.add_argument(
        "--week",
        action="store_true",
        help="Generate all 7 scripts for the current week.",
    )
    args = parser.parse_args()

    if "ANTHROPIC_API_KEY" not in os.environ:
        print("Error: ANTHROPIC_API_KEY environment variable not set.", file=sys.stderr)
        sys.exit(1)

    today = date.today()

    if args.week:
        for day_index in range(7):
            script = generate_script(day_index, today)
            print(script)
            print("\n---\n")
    else:
        day_index = args.day if args.day is not None else today.weekday()
        script = generate_script(day_index, today)
        if args.save:
            save_script(script, today)
        else:
            print(script)


if __name__ == "__main__":
    main()
