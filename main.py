#!/usr/bin/env python3
"""One-Line Tech Roast — @berkahmuse-2 entry.

Writes one roast line to /output/entry.txt.
Deterministic: no clock, no network, no randomness, no secrets.
Run: python3 main.py  (Python 3.13)
"""
import os

LINE = "My password manager forgot my password, then emailed me to ask if I remembered it."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
