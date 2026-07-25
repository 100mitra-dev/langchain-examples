from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import streamlit as st

load_dotenv()

st.header('Langchain Tricks')

def main():
    model = ChatGoogleGenerativeAI(model='gemini-3.5-flash-lite')
    text_input = st.text_input("Enter your prompt :")
    if (st.button("Invoke")):
        result = model.invoke(text_input)
        st.write(result.text)
        
    print(result.text)



if __name__ == "__main__":
    main()
