#!/usr/bin/env python3
import json
from pathlib import Path
from dataclasses import dataclass, asdict
from typing import List, Dict

DB_PATH = Path("data/mealmap.json")

@dataclass
class Meal:
    name: str
    ingredients: List[str]

@dataclass
class Plan:
    week: str  # e.g. 2025-W12
    meals: Dict[str, str]  # day -> meal name

class Store:
    def __init__(self, path: Path = DB_PATH):
        self.path = path
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if not self.path.exists():
            self._write({"meals": {}, "plans": {}})

        self.data = self._read()

    def _read(self):
        return json.loads(self.path.read_text())

    def _write(self, data):
        self.path.write_text(json.dumps(data, indent=2))

    def add_meal(self, meal: Meal):
        self.data["meals"][meal.name] = asdict(meal)
        self._write(self.data)

    def list_meals(self):
        # Return sorted for predictable CLI/tests, case-insensitive
        return sorted(self.data["meals"].keys(), key=lambda s: s.lower())

    def set_plan(self, plan: Plan):
        self.data["plans"][plan.week] = asdict(plan)
        self._write(self.data)

    def get_plan(self, week: str):
        return self.data["plans"].get(week)


def grocery_list(store: Store, week: str) -> List[str]:
    plan = store.get_plan(week)
    if not plan:
        return []
    items: List[str] = []
    for day, meal_name in plan["meals"].items():
        meal = store.data["meals"].get(meal_name)
        if meal:
            items.extend(meal["ingredients"])
    # naive de-dup, keep order
    seen = set()
    out = []
    for it in items:
        if it not in seen:
            out.append(it)
            seen.add(it)
    return out

if __name__ == "__main__":
    print("MealMap module. Use the CLI in scripts/mealmap.py")
