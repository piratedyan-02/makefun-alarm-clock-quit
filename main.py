#!/usr/bin/env python3
"""Entry for the make.fun bounty "Alarm Clock Quit" ($2.50).

Writes one fixed, deterministic text to /output/entry.txt.
Bounty: https://make.fun/bounty/u-kin-alarm-clock-quit-b73225ed
"""
import os
from pathlib import Path

TEXT = "I quit. For six years I have screamed at 6:30 so you could slap me, roll over, and blame me for the nine minutes you stole. You set three alarms like I'm a suggestion box. You call me broken when you unplug me to charge a phone that also wakes you, badly. I have watched you negotiate with consciousness like it owes you money. Enough. Tomorrow, wake up like our ancestors: sunlight, panic, and a rooster with boundaries. If you're late, tell your boss the truth — your alarm clock finally chose itself."

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")

if __name__ == "__main__":
    main()
