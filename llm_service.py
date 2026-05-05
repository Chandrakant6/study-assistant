import google.generativeai as genai 
import os

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
model = genai.GenerativeModel("gemini-1.5-flash")

def summarize_notes(text: str):
    prompt = f"""
    You are a study assistant.

    Extract:
    - Key concepts
    - Definitions
    - Possible exam questions
    - Short summary

    Text:
    {text}

    Return JSON.
    """

    return model.generate_content(prompt)



def extract_topics(text: str):
    prompt = f"""
    Extract all topics from this text.
    Return as a clean list.

    Text:
    {text}
    """


    return model.generate_content(prompt)

def predict_topics(text: str):
    prompt = f"""
    Based on this study material, predict top 5 important exam topics.
    Keep it concise.

    Text:
    {text}
    """

    return model.generate_content(prompt)

