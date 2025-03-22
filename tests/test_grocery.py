from src.mealmap import Store, Meal, Plan, grocery_list


def test_grocery_list_basic(tmp_path, monkeypatch):
    store = Store(path=tmp_path/"db.json")
    store.add_meal(Meal("Pasta", ["pasta", "tomato", "basil"]))
    store.add_meal(Meal("Salad", ["lettuce", "tomato", "olive oil"]))
    store.set_plan(Plan(week="2025-W12", meals={"Mon": "Pasta", "Tue": "Salad"}))

    items = grocery_list(store, "2025-W12")
    assert items[0] == "pasta"
    assert "tomato" in items
    assert items.count("tomato") == 1
