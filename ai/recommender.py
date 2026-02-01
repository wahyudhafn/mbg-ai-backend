# ai/recommender.py

def recommend_menu(age: int, nutrition: dict):
    """
    Standar kasar AKG anak 7–12 tahun
    """

    AKG = {
        "protein": 35,
        "calories": 1600
    }

    recommendations = []
    status = "cukup"

    if nutrition["protein"] < AKG["protein"]:
        status = "kurang_protein"
        recommendations.extend([
            "Tambah 1 telur rebus",
            "Tambah tempe 50 gram",
            "Susu 1 gelas"
        ])

    if nutrition["calories"] < AKG["calories"] * 0.3:
        recommendations.append("Tambah porsi karbohidrat")

    return {
        "status": status,
        "recommendations": recommendations,
        "current_nutrition": nutrition,
        "akg_reference": AKG
    }
