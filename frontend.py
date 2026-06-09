import streamlit as st
import requests

st.set_page_config(page_title="Local Chef Bot", page_icon="🍳")

st.title("🍳 Local AI Chef")
st.markdown("Enter your available ingredients, and I'll generate a recipe locally!")

ingredients = st.text_input("What do you have?", placeholder="e.g., Chicken, Soy Sauce, Garlic")

if st.button("Generate Recipe"):
    if not ingredients:
        st.warning("Please enter some ingredients first.")
    else:
        with st.spinner("Chef is thinking..."):
            try:
                response = requests.post(
                    "http://localhost:8000/generate_recipe", 
                    json={"ingredients": ingredients}
                )
                
                if response.status_code == 200:
                    recipe = response.json()
                    
                    st.success(f"**{recipe.get('name', 'Recipe')}**")
                    
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.subheader("Ingredients")
                        for item in recipe.get('ingredients', []):
                            st.write(f"• {item}")
                            
                    with col2:
                        st.subheader("Instructions")
                        for i, step in enumerate(recipe.get('steps', [])):
                            st.write(f"**{i+1}.** {step}")
                else:
                    st.error(f"Error: {response.text}")
                    
            except Exception as e:
                st.error(f"Failed to connect to backend. Is it running? Error: {e}")

st.markdown("---")
st.caption("Powered by Llama 3.2 (Local) & Ollama")