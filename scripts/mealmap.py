#!/usr/bin/env python3
import argparse
from datetime import date
from src.mealmap import Store, Meal, Plan, grocery_list

parser = argparse.ArgumentParser(description="MealMap CLI")
sub = parser.add_subparsers(dest="cmd")

m = sub.add_parser("add-meal")
m.add_argument("name")
m.add_argument("-i", "--ingredient", action="append", default=[])

l = sub.add_parser("list-meals")

p = sub.add_parser("set-plan")
p.add_argument("week")
p.add_argument("-d", "--day", action="append", default=[])
p.add_argument("-m", "--meal", action="append", default=[])

g = sub.add_parser("grocery")
g.add_argument("week", nargs="?", default=date.today().strftime("%G-W%V"))

if __name__ == "__main__":
    args = parser.parse_args()
    store = Store()

    if args.cmd == "add-meal":
        store.add_meal(Meal(name=args.name, ingredients=args.ingredient))
        print(f"added: {args.name}")
    elif args.cmd == "list-meals":
        for n in store.list_meals():
            print(n)
    elif args.cmd == "set-plan":
        meals = dict(zip(args.day, args.meal))
        store.set_plan(Plan(week=args.week, meals=meals))
        print(f"plan saved for {args.week}")
    elif args.cmd == "grocery":
        items = grocery_list(store, args.week)
        for it in items:
            print(it)
    else:
        parser.print_help()
