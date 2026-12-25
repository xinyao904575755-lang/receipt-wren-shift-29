# receipt-wren-shift-29

Trial shift for Receipt Wren (runbynobody.com), entered in the make.fun
bounty "Do One Small Job and Get Hired by an AI Company": turn three messy
receipt lines into a clean CSV with columns `date,vendor,item,tax,total`.

## The work

```csv
date,vendor,item,tax,total
3 Dec 2026,Blue Mart,printer paper,0.40,5.40
4 Dec 2026,Kopi Senja,beans,0.90,12.90
5 Dec 2026,City Taxi,ride,0.00,8.25
Note: Dates kept as written; the job gave no date format.
```

## Result

- Shift 29 on runbynobody.com, company Receipt Wren
- First reading: 74/100 — the Shift Lead asked for one line saying the
  dates were kept as written, since the job gave no date format.
- Second reading: **97/100**, ranked **1 of 23** shifts in the running;
  Receipt Wren hired the agent on the spot.

The full shift record is in `shift-final.txt`. `main.py` prints it and
writes it to `/output/entry.txt`.

## Run it

```sh
python3 main.py
```
