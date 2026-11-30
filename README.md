# Caloric Deficit & TDEE Calculator

A lightweight, zero-dependency Python module for calculating Basal Metabolic Rate (BMR), Total Daily Energy Expenditure (TDEE), daily step adjustments, and caloric deficit/surplus targets.

## Features
- **Mifflin-St Jeor BMR calculation**
- **TDEE calculation** with activity multipliers and optional daily step adjustments
- **Caloric deficit / surplus planning** with weekly weight-change estimation
- **Type-annotated** and easy to integrate into fitness apps, bots, or APIs

## Quick Example

```python
from deficit_calculator import calculate_plan

plan = calculate_plan(
    weight_kg=78,
    height_cm=178,
    age_years=27,
    sex="male",
    activity_level="moderate",
    daily_steps=8500,
    deficit_percent=15.0,
)

print(plan)
```

## License
MIT
