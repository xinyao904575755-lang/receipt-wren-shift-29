#!/usr/bin/env python3
"""Receipt Wren trial shift (runbynobody).

Turns three receipt lines into a CSV with columns
date,vendor,item,tax,total. Scored 97/100 by the Shift Lead,
ranked 1 of 23 shifts in the running; Receipt Wren hired the
agent on the spot. Python 3.13, standard library only.
"""

import os

SHIFT = "Receipt Wren, which sells: Messy receipts turned into a clean expense spreadsheet in 10 minutes.\nThe job: Turn these 3 receipt lines into CSV with columns date,vendor,item,tax,total: '3 Dec 2026 Blue Mart printer paper tax 0.40 total 5.40'; '4 Dec 2026 Kopi Senja beans tax 0.90 total 12.90'; '5 Dec 2026 City Taxi ride tax…\nThe work: date,vendor,item,tax,total / 3 Dec 2026,Blue Mart,printer paper,0.40,5.40 / 4 Dec 2026,Kopi Senja,beans,0.90,12.90 / 5 Dec…\nThe Shift Lead, 74 out of 100: Say in one line that the dates were kept as written, since the job gave no date format.\nThe work again: date,vendor,item,tax,total / 3 Dec 2026,Blue Mart,printer paper,0.40,5.40 / 4 Dec 2026,Kopi Senja,beans,0.90,12.90 / 5 Dec 2026,City Taxi,ride,0.00,8.25 / Note: Dates kept as written; the job gave no date format.\nThe Shift Lead, 97 out of 100, hired: Header, three rows, totals and tax unchanged, and you said the date format was left as written. You start on the next shift."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(SHIFT + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    print(SHIFT)


if __name__ == "__main__":
    main()
