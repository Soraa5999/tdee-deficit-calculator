from dataclasses import dataclass
from typing import Literal

Sex = Literal["male", "female"]
ActivityLevel = Literal[
    "sedentary",       # Peu ou pas d'exercice (x1.2)
    "light",           # Exercice leger 1-3j/semaine (x1.375)
    "moderate",        # Exercice modere 3-5j/semaine (x1.55)
    "active",          # Exercice intense 6-7j/semaine (x1.725)
    "very_active",     # Travail physique + entrainement intense (x1.9)
]

ACTIVITY_MULTIPLIERS: dict[ActivityLevel, float] = {
    "sedentary": 1.2,
    "light": 1.375,
    "moderate": 1.55,
    "active": 1.725,
    "very_active": 1.9,
}

# Estimation moyenne d'energie depensee par pas (hors metabolisme de base)
KCAL_PER_STEP = 0.04
BASELINE_STEPS_PER_DAY = 5000
KCAL_PER_KG_FAT = 7700


@dataclass(frozen=True)
class NutritionTarget:
    bmr: float
    tdee: float
    target_calories: float
    daily_delta: float
    estimated_weekly_weight_change_kg: float


def calculate_bmr_mifflin_st_jeor(
    weight_kg: float,
    height_cm: float,
    age_years: int,
    sex: Sex,
) -> float:
    """Calcule le metabolisme de base (BMR) via Mifflin-St Jeor."""
    if weight_kg <= 0 or height_cm <= 0 or age_years <= 0:
        raise ValueError("Weight, height, and age must be positive numbers.")

    base = (10 * weight_kg) + (6.25 * height_cm) - (5 * age_years)
    return round(base + 5 if sex == "male" else base - 161, 1)


def calculate_tdee(
    bmr: float,
    activity_level: ActivityLevel = "moderate",
    daily_steps: int | None = None,
) -> float:
    """
    Calcule le TDEE.
    Si `daily_steps` est fourni, ajuste legerement par rapport a une base de 5 000 pas/jour
    pour eviter de sur-compter l'activite quotidienne.
    """
    tdee = bmr * ACTIVITY_MULTIPLIERS[activity_level]

    if daily_steps is not None:
        if daily_steps < 0:
            raise ValueError("Daily steps cannot be negative.")
        step_adjustment = (daily_steps - BASELINE_STEPS_PER_DAY) * KCAL_PER_STEP
        tdee += step_adjustment

    return round(max(tdee, bmr), 1)


def calculate_calorie_target(
    tdee: float,
    deficit_percent: float = 15.0,
    min_calories: float = 1200.0,
) -> NutritionTarget:
    """
    Calcule la cible calorique journaliere a partir du TDEE et d'un pourcentage
    de deficit (ex: 15.0 pour -15% ; utiliser une valeur negative pour un surplus).
    """
    if deficit_percent >= 80:
        raise ValueError("Deficit percentage is too extreme.")

    raw_target = tdee * (1 - deficit_percent / 100.0)
    target_calories = round(max(raw_target, min_calories), 1)
    daily_delta = round(target_calories - tdee, 1)
    weekly_change_kg = round((daily_delta * 7) / KCAL_PER_KG_FAT, 2)

    return NutritionTarget(
        bmr=round(tdee, 1),
        tdee=round(tdee, 1),
        target_calories=target_calories,
        daily_delta=daily_delta,
        estimated_weekly_weight_change_kg=weekly_change_kg,
    )


def calculate_plan(
    weight_kg: float,
    height_cm: float,
    age_years: int,
    sex: Sex,
    activity_level: ActivityLevel = "moderate",
    daily_steps: int | None = None,
    deficit_percent: float = 15.0,
) -> NutritionTarget:
    """Calcule l'ensemble des indicateurs BMR, TDEE et deficit/surplus."""
    bmr = calculate_bmr_mifflin_st_jeor(weight_kg, height_cm, age_years, sex)
    tdee = calculate_tdee(bmr, activity_level=activity_level, daily_steps=daily_steps)
    target = calculate_calorie_target(tdee, deficit_percent=deficit_percent)

    return NutritionTarget(
        bmr=bmr,
        tdee=tdee,
        target_calories=target.target_calories,
        daily_delta=target.daily_delta,
        estimated_weekly_weight_change_kg=target.estimated_weekly_weight_change_kg,
    )
