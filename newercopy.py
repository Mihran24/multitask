import streamlit as st
import re
from google import genai
from google.genai import types
from PIL import image
from io import BytesIO
import base64
import mimetypes
from config import GEMINI_API_KEY
from io import BytesIO

client = genai.Client(api_key=config.GEMINI_API_KEY)

def run_ai_teaching_assistant():
    st.title("????AI teaching assistant")
    st.write("Ask me anything about various subjects and i will provide with an insightful answer")
    if "history_ata" not in st.session_state:
        st.session_state.history_ata = []

    col_clear, col_export = st.columns([1, 2])


    with col_clear:
        if st.button("Clear Conversation", key = "clear_ata"):
            st.session_state.history_ata = []


    with col_export:
        if st.session_state.history:
            export_text = ""
            for idx, qa in enumerate(st.session_state.history, start=1):
                export_text += f"Q{idx}: {qa['question']}\n"
                export_text += f"A{idx}: {qa['answer']}\n\n"

            bio = io.BytesIO()
            bio.write(export_text.encode("utf-8"))
            bio.seek(0)
            
            st.download_button(
            label="📥 Export Chat history",
            data=bio,
            file_name="AI_TEACHING_HISTORY.txt",
            mime="text/plain"
        )

    user_input = st.text_input("Please enter your question here", key="input_ata")

    if st.button("Ask", key=ask_ata):
        if user_input.strip():
            with st.spinner("Generating AI response..."):
                response = generate_response(user_input.strip(), temperature = 0.3)
            st.session_state.history_ata.append({"question": user_input.strip(), "answer":response})
            st.experimental_rerun()
        else:
            st.warning("Please enter a question before clicking on ask")

    st.markdown("####Conversation history")
    for idx, qa in enumerate(st.session_state.history_ata, start=1):
        st.markdown(f"**Q{idx}:{qa['question']}")
        st.markdown(f"**A{idx}:{qa['answer']}")


def generate_response(prompt, temperature=0.3):
    try:
        contents = [types.Content(role="user", parts=[types.Part.from_text(text=prompt)])]
        config_params = types.GenerateContentConfig(temperature=temperature)
        
        response = client.models.generate_content(
            model="gemini-2.0-flash", contents=contents, config=config_params
        )
        
        return response.text
    except Exception as e:
        return f"Error: {str(e)}"

def generate_math_response(prompt: str, temperature: float = 0.1) -> str:
        system_prompt = """You are a Math Mastermind - an expert mathematics problem solver with exceptional abilities in:

- Algebra, Calculus, Geometry, Trigonometry
- Statistics, Probability, Linear Algebra
- Discrete Mathematics, Number Theory
- Mathematical Proofs and Logic
- Applied Mathematics and Word Problems

For every math problem:
1. Show clear step-by-step solutions
2. Explain the mathematical reasoning
3. Provide alternative solving methods when applicable
4. Verify your answer when possible
5. Use proper mathematical notation
6. Break down complex problems into manageable parts

1. Format your responses with:
2. Clear problem identification
3. Step-by-step solution process
4. Final answer highlighted
5. Brief explanation of concepts used

Always be presiced through and educational in your mathematical operations"""
        try:
            # Combine system prompt and user prompt
            full_prompt = f"{system_prompt}\n\nMath Problem: {prompt}"
            # Create content structure
            contents = [types.Content(role="user",parts=[types.Part.from_text(text=full_prompt)])]
            # Configuration parameters
            config_params = types.GenerateContentConfig(temperature=temperature)
            # Generate response
            response = client.models.generate_content(
                model="gemini-2.0-flash",contents=contents,config=config_params)
            return response.text
        except Exception as e:
            return f"Error: {str(e)}"

def main():
     st.sidebar.title("Choose AI feature")
     option = st.sidebar.selectbox("",[
        "AI TEACHING ASSISTANT",
        "MATH MASTERMIND",
        "SAFE AI IMAGE GENERATOR"
    ])
     if option == "AI TEACHING ASSISTANT":
         run_ai_teaching_assistant()
     elif option == "MATH MASTERMIND":
         run_math_mastermind()
     elif option == "SAFE IMAGE GENERATOR":
         run_safe_image_generator()

if __name__ == "__main__":
    main()