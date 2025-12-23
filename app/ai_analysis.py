import google.generativeai as genai

genai.configure(api_key="YOUR_GEMINI_API_KEY")

def analyze_sector(sector: str, news: list):
    model = genai.GenerativeModel("gemini-pro")

    prompt = f"""
    Analyze the Indian {sector} sector using the following news:

    {news}

    Provide:
    - Market overview
    - Key trends
    - Trade opportunities
    - Risks
    """

    response = model.generate_content(prompt)
    return response.text
