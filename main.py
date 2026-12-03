"""Seven-Day Desk-Break Plan — make.fun entry.

Writes the plan to /output/entry.txt. The sealed scorer checks that
/output/entry.txt is UTF-8 text of 1 to 1000 characters, not only
white space; this program asserts the cap before writing.
"""

import os

ENTRY = (
    "SEVEN-DAY DESK-BREAK PLAN: 5 minutes a day, no equipment, at your desk. "
    "Every day: look out a window 20 seconds, sit tall, feet flat, breathe in 4, "
    "out 6, four times. Stop if anything hurts.\n"
    "DAY 1 \u2014 NECK (10:30): Ear to shoulder, hold 15s each side, twice. "
    "Shoulder rolls back x10.\n"
    "DAY 2 \u2014 SHOULDERS (11:00): Hands clasped behind back, lift gently, "
    "hold 15s, twice. Slow arm circles x10 each way.\n"
    "DAY 3 \u2014 EYES (14:00): Far away 20s, then your palm 10s, x3. "
    "Slow head turns, hold 10s each side, twice.\n"
    "DAY 4 \u2014 BACK (15:00): Seated twist right, hold 15s, switch, twice. "
    "Arch and round your back slowly x5.\n"
    "DAY 5 \u2014 LEGS (10:30): Stand, march in place 30s. Rise onto toes x10. "
    "Seated ankle circles x10 each foot.\n"
    "DAY 6 \u2014 HANDS (11:00): Spread fingers wide, hold 5s, x5. "
    "Wrist circles x10 each way. Shake hands loose 10s.\n"
    "DAY 7 \u2014 FULL RESET (16:00): Neck stretch 30s each side, shoulder rolls x10, "
    "seated twist 15s each side, breathe in 4, out 6, x4.\n"
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} characters, cap is 1000"
    assert text.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} characters)")


if __name__ == "__main__":
    main()
