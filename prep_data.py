import pandas as pd
from datasets import load_dataset
import json
import os
import re
import ast


DATASET_ID = "EmTpro01/recipe-nlg-50k" 
TARGET_COUNT = 50000 
OUTPUT_DIR = "data/processed"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "train_50k.jsonl")

os.makedirs(OUTPUT_DIR, exist_ok=True)

def clean_text(text):
    if not isinstance(text, str):
        return ""

    text = text.replace("<extra_id_99>", " ") 
    return re.sub(r'\s+', ' ', text).strip()

def strict_parse_list(val):
    """
    Specifically fixes the <extra_id_99> issue.
    """
    if isinstance(val, list):
        return val
    
    if isinstance(val, str):

        if "<extra_id_99>" in val:
            items = val.split("<extra_id_99>")
            return [x.strip() for x in items if x.strip()]
            

        try:
            parsed = ast.literal_eval(val)
            if isinstance(parsed, list):
                return parsed
        except:
            pass
            
        return [x.strip() for x in val.split(',') if x.strip()]
    return []

def format_recipe_output(row):
    title = clean_text(row.get('title', 'Untitled Recipe'))
    
    # Get raw data
    raw_ingredients = row.get('ingredients', row.get('NER', []))
    raw_instructions = row.get('directions', row.get('instructions', []))

    # Parse with the NEW strict parser
    ingredients = strict_parse_list(raw_ingredients)
    directions = strict_parse_list(raw_instructions)

    # Filter bad recipes
    if not ingredients or len(ingredients) < 3:
        return None
    if not directions or len(directions) < 3:
        return None

    # Format cleanly
    ing_text = "\n".join([f"- {ing}" for ing in ingredients])
    step_text = "\n".join([f"{i+1}. {step}" for i, step in enumerate(directions)])

    return f"Title: {title}\n\nIngredients:\n{ing_text}\n\nInstructions:\n{step_text}"

def main():
    print(f"Downloading dataset: {DATASET_ID}...")
    dataset = load_dataset(DATASET_ID, split="train")

    print(f"Dataset loaded. Processing to remove <extra_id_99> garbage...")
    
    valid_records = []
    
    for row in dataset:
        # Format the output (clean the garbage)
        formatted_output = format_recipe_output(row)
        if not formatted_output:
            continue

        # Clean the input ingredients too
        raw_ings = row.get('ingredients', row.get('NER', []))
        parsed_ings = strict_parse_list(raw_ings)
        
        record = {
            "instruction": "You are a helpful chef. Generate a recipe title, ingredient list, and instructions based on the provided food items.",
            "input": ", ".join(parsed_ings), 
            "output": formatted_output
        }

        valid_records.append(record)

        if len(valid_records) % 1000 == 0:
            print(f"Collected {len(valid_records)} CLEAN recipes...", end="\r")

        if len(valid_records) >= TARGET_COUNT:
            break

    print(f"\nSaving {len(valid_records)} records to {OUTPUT_FILE}...")
    
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        for record in valid_records:
            f.write(json.dumps(record) + "\n")

    print("SUCCESS! Data is now genuinely clean.")

if __name__ == "__main__":
    main()