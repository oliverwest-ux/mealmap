#!/usr/bin/env python3
from src.mealmap import Store, Meal, Plan

if __name__ == "__main__":
    s = Store()
    s.add_meal(Meal("Stir Fry", ["noodles","soy sauce","broccoli"]))
    s.add_meal(Meal("Omelette", ["eggs","cheese","spinach"]))
    s.set_plan(Plan(week="2025-W13", meals={"Mon":"Stir Fry","Tue":"Omelette"}))
    print("seeded")
