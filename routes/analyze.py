from fastapi import APIRouter, UploadFile, File, HTTPException
from ai.vision import detect_food
from ai.nutrition import get_nutrition, calculate_total
import shutil
import os

router = APIRouter()

@router.post("/analyze")
async def analyze_food(file: UploadFile = File(...)):
    try:
        # Pastikan folder temp ada
        os.makedirs("temp", exist_ok=True)

        image_path = f"temp/{file.filename}"

        # Simpan file
        with open(image_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # Deteksi makanan (AI)
        vision_result = detect_food(image_path)

        # Ambil nutrisi per 100 gram
        nutrition_100g = get_nutrition(vision_result["food_name"])

        # Hitung total nutrisi
        total_nutrition = calculate_total(
            nutrition_100g,
            vision_result["portion_gram"]
        )

        return {
            "food": vision_result["food_name"],
            "portion": vision_result["portion_gram"],
            "confidence": vision_result["confidence"],
            "nutrition": total_nutrition
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Gagal analisis makanan: {str(e)}"
        )
