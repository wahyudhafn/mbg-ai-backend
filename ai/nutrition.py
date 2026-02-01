import requests

def get_nutrition(food_name: str):
    url = "https://world.openfoodfacts.org/cgi/search.pl"
    params = {
        "search_terms": food_name,
        "search_simple": 1,
        "action": "process",
        "json": 1,
        "page_size": 1
    }

    res = requests.get(url, params=params).json()
    if res["count"] == 0:
        return None

    nutriments = res["products"][0].get("nutriments", {})

    return {
        "calories": nutriments.get("energy-kcal_100g", 0),
        "protein": nutriments.get("proteins_100g", 0),
        "fat": nutriments.get("fat_100g", 0),
        "carbs": nutriments.get("carbohydrates_100g", 0),
    }


def calculate_total(nutrition_100g, portion):
    factor = portion / 100
    return {k: v * factor for k, v in nutrition_100g.items()}
