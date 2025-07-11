from langchain_google_genai import ChatGoogleGenerativeAI

from langchain_core.prompts import PromptTemplate,load_prompt

from dotenv import load_dotenv

import streamlit as st


load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-1.5-flash")


# Now making a simple UI

st.header("Research tool")

paper_input = st.selectbox(
    "Select Research Paper Name",
    [
        "Attention Is All You Need",
        "BERT: Pre-training of Deep Bidirectional Transformers",
        "gemini-1.5-flash: Language Models are Few-Shot Learners",
        "Diffusion Models Beat GANs on Image Synthesis",
    ],
)
style_input = st.selectbox(
    "Select Explanation Style",
    ["Beginner-Friendly", "Technical", "Code Oriented", "Mathematical"],
)
length_input = st.selectbox(
    "Select Explanation Length",
    [
        "Short (1-2 paragraphs)",
        "Medium (3-5 paragraphs)",
        "Long (detailed explanation)",
    ],
)

##include the template.json which is created on 2_prompt_generator

prompt_template=load_prompt('template.json')


prompt = prompt_template.invoke({
    "paper_input": paper_input,
    "style_input": style_input,
    "length_input": length_input,
})

if st.button('Summerize'):
    result=model.invoke(prompt)
    st.write(result.content)