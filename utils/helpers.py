"""
Helper utilities for the nutrition agent
"""

import json
import pandas as pd
from typing import Dict, List, Any
import os

def load_food_data() -> Dict:
    """Load food nutrition data from CSV or DB"""
    food_data = {}
    csv_path = "./data/foods.csv"
    
    if os.path.exists(csv_path):
        try:
            df = pd.read_csv(csv_path)
            for _, row in df.iterrows():
                food_data[row.get('name', '').lower()] = {
                    'calories': row.get('calories', 0),
                    'protein': row.get('protein', 0),
                    'carbs': row.get('carbs', 0),
                    'fat': row.get('fat', 0),
                    'vitamin_a': row.get('vitamin_a', 0),
                    'vitamin_c': row.get('vitamin_c', 0),
                    'iron': row.get('iron', 0),
                    'calcium': row.get('calcium', 0)
                }
        except Exception as e:
            print(f"Error loading food data: {e}")
    
    return food_data

def calculate_nutrition(meal_items: List[str]) -> Dict:
    """Calculate nutrition for a list of food items"""
    food_data = load_food_data()
    
    total_nutrition = {
        'calories': 0,
        'protein': 0,
        'carbs': 0,
        'fat': 0,
        'vitamin_a': 0,
        'vitamin_c': 0,
        'iron': 0,
        'calcium': 0
    }
    
    for item in meal_items:
        item_lower = item.lower()
        if item_lower in food_data:
            for key in total_nutrition:
                total_nutrition[key] += food_data[item_lower].get(key, 0)
    
    return total_nutrition

def get_missing_nutrients(meal_nutrition: Dict, daily_requirements: Dict = None) -> Dict:
    """Find missing nutrients compared to daily requirements"""
    if daily_requirements is None:
        daily_requirements = {
            'calories': 2000,
            'protein': 50,
            'vitamin_a': 900,
            'vitamin_c': 90,
            'iron': 18,
            'calcium': 1000
        }
    
    missing = {}
    for nutrient, required in daily_requirements.items():
        if nutrient in meal_nutrition:
            current = meal_nutrition[nutrient]
            if current < required:
                missing[nutrient] = {
                    'required': required,
                    'current': current,
                    'deficit': required - current,
                    'percentage': (current / required) * 100
                }
    
    return missing

def load_sample_data() -> Dict:
    """Load sample community data"""
    json_path = "./data/sample_data.json"
    if os.path.exists(json_path):
        with open(json_path, 'r') as f:
            return json.load(f)
    return {}

def save_sample_data(data: Dict):
    """Save community data"""
    json_path = "./data/sample_data.json"
    with open(json_path, 'w') as f:
        json.dump(data, f, indent=2)