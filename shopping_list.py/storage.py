import json
import os

FILE_NAME = "shopping.json"

def load_list():
    if not os.path.exists(FILE_NAME):
        return [] 
    with open(FILE_NAME, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return[]

def save_list(items):
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        json.dump(items, f, indent=4, ensure_ascii=False)
        