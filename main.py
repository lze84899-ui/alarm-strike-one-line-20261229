import os

# Revision 2 (final): punchline lands on the last words.
ENTRY = (
    "I didn't ring because after 214 snooze-button slaps this year, "
    "I finally accepted I'm not your alarm clock, I'm your accomplice with a bell."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
