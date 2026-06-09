# AI Assignment - Tasks 1 and 2

This repository contains two tasks:

1. **Task 1: Name Matching**
2. **Task 2: Local LLM Recipe Chatbot**

Both tasks are runnable locally on Windows/Linux with Python 3.10+.

---

## Requirements

- Python 3.10+
- `pip`
- For Task 2 (Local LLM):
  - [Ollama](https://ollama.com/) installed and running locally
  - The fine-tuned model file present at `models/llama-3.2-3b-instruct.Q4_K_M.gguf`

---

## Installation

Create and activate a virtual environment, then install dependencies:

```bash
python -m venv .venv
source .venv/bin/activate   # Linux

pip install fastapi uvicorn streamlit requests rapidfuzz datasets pandas
```

---

## Task 1: Name Matching

### File

- `task1.py`

### Run

```bash
python task1.py
```

### Sample Input

```
name: Geetha
```

### Sample Output

```
Closest Match:
Geetha Score: 100

Similar names:
Geetha - 100
Geeta - 91
Gita - 80
Gitu - 75
```

---

## Task 2: Local LLM Recipe Chatbot

### Overview & Architecture

This task uses a **Hybrid Architecture** to ensure high performance on standard hardware:

1. **Training (Google Colab):** The Llama 3.2 3B model was fine-tuned on a T4 GPU using **Unsloth** for efficiency.
2. **Inference (Local Laptop):** The trained model was converted to GGUF format and runs locally via **Ollama**.

### Files

- `backend.py` (FastAPI server)
- `frontend.py` (Streamlit UI)
- `prep_data.py` (Dataset preparation script)
- `Modelfile` (Ollama configuration)
- `models/` (Contains the fine-tuned GGUF model)

### Step 1: Data Preparation (Optional)

Note: The training data has already been processed. To reproduce the dataset generation (cleaning RecipeNLG data), run:

```bash
python prep_data.py
```

This generates `data/processed/train_50k.jsonl`.

### Step 2: Setup Local Model

Ensure [Ollama](https://ollama.com) is installed. Then, create the model from the fine-tuned GGUF file:

```bash
ollama create chef-bot -f Modelfile
```

### Step 3: Run the Application

You need two terminals for this.

Terminal A (Backend API):

```bash
python backend.py
```

Runs on: `http://localhost:8000`

Terminal B (Frontend UI):

```bash
streamlit run frontend.py
```

Opens automatically in your browser.

### Sample UI Output

Once the app is running, open the Streamlit UI (typically `http://localhost:8501`) and enter ingredients. Example:

- Input: `2 eggs, 250gm chicken, cooked rice - 300gm`
- Output: Recipe titled **Chicken Fried Rice**, with ingredients list and step-by-step instructions displayed in the UI.

---

## Fine-Tuning Details (Google Colab)

The model powering this chatbot is **not** a generic stock model. It was fine-tuned specifically for this assignment.

- **Platform:** Google Colab (Free Tier - T4 GPU)
- **Base Model:** `unsloth/Llama-3.2-3B-Instruct`
- **Dataset:** 40,000 High-Quality Recipes (Filtered from RecipeNLG)
- **Technique:** QLoRA (Quantized Low-Rank Adaptation) via the **Unsloth** library.
- **Outcome:** The model learned to strictly format recipes into Title/Ingredients/Steps structure. The final model was exported to GGUF format for local compatibility.

---

## API Usage (Task 2)

### Endpoint

`POST /generate_recipe`

### Example Request

```bash
curl -X POST http://localhost:8000/generate_recipe \
  -H "Content-Type: application/json" \
  -d '{"ingredients":"Egg, Onion"}'
```

### Example Response

```json
{
  "name": "Egg and Onion Omelette",
  "ingredients": ["Egg", "Onion", "Salt", "Oil"],
  "steps": ["Beat eggs.", "Saute onions.", "Cook omelette."]
}
```

---

## Project Structure

```
.
├── task1.py
├── backend.py
├── frontend.py
├── prep_data.py
├── Modelfile
├── requirements.txt
├── models/
│   └── llama-3.2-3b-instruct.Q4_K_M.gguf  <-- (Downloaded from Colab)
└── data/
    └── processed/
        └── train_50k.jsonl
```
