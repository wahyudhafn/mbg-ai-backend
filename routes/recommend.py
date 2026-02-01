# routes/recommend.py

from fastapi import APIRouter
from pydantic import BaseModel
from ai.recommender import recommend_menu

router = APIRouter()

class NutritionInput(BaseModel):
    age: int
    nutrition_today: dict

@router.post("/recommend-menu")
def recommend(data: NutritionInput):
    return recommend_menu(data.age, data.nutrition_today)
