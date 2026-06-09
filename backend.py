from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import requests
import re

app = FastAPI()

class IngredientRequest(BaseModel):
    ingredients: str

def parse_text_to_json(text):
    
    response_data = {"name": "Chef's Creation", "ingredients": [], "steps": []}
    

    title_match = re.search(r'(?:Title|Recipe Name):\s*(.+)', text, re.IGNORECASE)
    if title_match:
        response_data["name"] = title_match.group(1).strip()
    else:
        lines = [l.strip() for l in text.split('\n') if l.strip()]
        if lines:
            response_data["name"] = lines[0].replace('Title:', '').strip()

    ing_matches = re.findall(r'(?:^|\n)[\-\*\•]\s+(.+)', text)
    if ing_matches:
        response_data["ingredients"] = [i.strip() for i in ing_matches]
    else:
        try:
            parts = re.split(r'Ingredients:|Instructions:|Directions:', text, flags=re.IGNORECASE)
            if len(parts) > 1:
                raw_ings = parts[1]
                response_data["ingredients"] = [line.strip() for line in raw_ings.split('\n') if line.strip() and not line.strip().startswith('Title')]
        except:
            pass

    step_matches = re.findall(r'(?:^|\n)\d+\.\s+(.+)', text)
    if step_matches:
        response_data["steps"] = [s.strip() for s in step_matches]
    else:
        try:
            parts = re.split(r'Instructions:|Directions:|Steps:', text, flags=re.IGNORECASE)
            if len(parts) > 1:
                raw_steps = parts[-1]
                response_data["steps"] = [line.strip() for line in raw_steps.split('\n') if line.strip()]
        except:
            pass

    
    if not response_data["ingredients"] and not response_data["steps"]:
        response_data["steps"] = [text]
        
    return response_data

@app.post("/generate_recipe")
def generate_recipe(request: IngredientRequest):
    prompt = f"""
    You are a helpful chef. 
    Task: Generate a creative recipe using these ingredients: {request.ingredients}.
    
    Format your response exactly like this:
    Title: [Recipe Name]
    
    Ingredients:
    - [Ingredient 1]
    - [Ingredient 2]
    
    Instructions:
    1. [Step 1]
    2. [Step 2]
    """
    
    url = "http://localhost:11434/api/generate"
    payload = {
        "model": "chef-bot",
        "prompt": prompt,
        "stream": False,
    }
    
    try:
        print(f"Sending prompt for: {request.ingredients}")
        response = requests.post(url, json=payload)
        response.raise_for_status()
        data = response.json()
        
        recipe_text = data['response']
        print(f"Raw AI Text: {recipe_text}")
        
        return parse_text_to_json(recipe_text)
        
    except Exception as e:
        print(f"Error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)