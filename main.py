"""The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You.

Angle: the alarm clock as a fed-up employee filing for a transfer
after being snoozed like it owed its owner money.
Gate: /output/entry.txt, UTF-8, 1-200 characters, not only whitespace.
Revised: kept the clock's own voice throughout; transfer request closes it.
"""

import os

TEXT = "'I rang four times. You hit snooze like it owed you money. I've filed for a transfer to a nightstand that respects me.'"


def main() -> None:
    assert 1 <= len(TEXT) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
