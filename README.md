# MealMap

MealMap is a personal project to explore planning weekly meals and generating simple grocery lists. It’s a tiny CLI-first tool with a JSON-backed store.

Status: very early, tinkering nights/weekends.

## Quick Start

- Create a virtualenv (optional) and install nothing (std lib only).
- Run the CLI: `python3 scripts/mealmap.py -h`

Example flow:

```
python3 scripts/mealmap.py add-meal Pasta -i pasta -i tomato -i basil
python3 scripts/mealmap.py add-meal Salad -i lettuce -i tomato -i "olive oil"
python3 scripts/mealmap.py set-plan 2025-W12 -d Mon -m Pasta -d Tue -m Salad
python3 scripts/mealmap.py grocery 2025-W12
```

Data is stored under `data/mealmap.json`.
