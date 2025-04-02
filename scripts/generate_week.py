#!/usr/bin/env python3
from datetime import date, timedelta
import sys

def week_string(dt: date) -> str:
    return dt.strftime("%G-W%V")

if __name__ == "__main__":
    start = date.today()
    weeks = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    for i in range(weeks):
        d = start + timedelta(weeks=i)
        print(week_string(d))
