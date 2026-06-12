import google.generativeai as genai

genai.configure(api_key="YOUR_GEMINI_API_KEY")

model = genai.GenerativeModel("gemini-1.5-flash")

def summarize_text(text):
    prompt = f"""
    Summarize the following YouTube transcript in concise bullet points:

    {text}
    """

    response = model.generate_content(prompt)

    return response.text