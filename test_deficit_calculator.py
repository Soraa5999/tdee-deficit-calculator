from deficit_calculator import calculate_bmr_mifflin_st_jeor, calculate_plan


def test_bmr_male_and_female():
    assert calculate_bmr_mifflin_st_jeor(80, 180, 28, "male") == 1790.0
    assert calculate_bmr_mifflin_st_jeor(65, 168, 30, "female") == 1389.0


def test_plan_with_deficit_and_steps():
    plan = calculate_plan(
        weight_kg=80,
        height_cm=180,
        age_years=28,
        sex="male",
        activity_level="moderate",
        daily_steps=9000,
        deficit_percent=15.0,
    )
    assert plan.bmr == 1790.0
    assert plan.tdee > plan.bmr
    assert plan.target_calories < plan.tdee
    assert plan.estimated_weekly_weight_change_kg < 0
