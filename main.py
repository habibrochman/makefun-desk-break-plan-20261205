#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan — make.fun bounty entry.

Writes one short text to /output/entry.txt: a day-by-day seven-day
desk-break plan for office workers, one routine per day of five minutes
or less, no equipment.
"""
import os

ENTRY = """7-DAY DESK-BREAK PLAN — 5 min/day, no equipment. Daily closer: far gaze 20s + 4 slow breaths (in 4, out 6). Gentle only — ease off if it pinches.
D1 10:00 Neck (4 min): glide chin straight back, eyes level, hold 5s x5; ear toward shoulder, 15s each side, no pulling.
D2 11:30 Eyes (3 min): set 20-20-20 for the day — every 20 min, look 20 ft away 20s; 10 slow blinks; cover closed eyes with warm palms 30s.
D3 14:00 Shoulders (4 min): shoulder rolls back x10, then forward x10; squeeze blades together, hold 5s x8; arms overhead 20s.
D4 15:30 Back (4 min): seated twist, both feet flat, hips still, hold 20s each side, twice; seated cat-cow, slow, x6.
D5 10:30 Hands (3 min): wrist circles x10 each way; finger spreads x10; prayer stretch, palms together, hold 20s.
D6 16:00 Legs (4 min): calf raises x10, hand on chair; march on the spot 30s; ankle circles x10/foot.
D7 17:00 Reset (5 min): your best move of each day, 30s apiece; slow neck half-sweeps x5 each way — never a full circle."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
