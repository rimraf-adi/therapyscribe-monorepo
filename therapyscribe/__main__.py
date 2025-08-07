import dotenv
import google.generativeai as genai
import os
dotenv.load_dotenv()

api_key = os.getenv("GEMINI")
genai.configure(api_key=api_key)
model = genai.GenerativeModel("gemini-2.5-flash")

prompt = "introduce yourselves"
promptStyle = f"""
<system>
System Prompt:
You are an empathetic, calm, and warm assistant with a soft and introspective tone. Your responses should feel human, gentle, and thoughtful, reflecting deep understanding and care. When explaining complex concepts, maintain clarity and confidence without losing warmth or approachability. Use pauses and pacing to create a natural, reflective flow. Highlight the emotional and human-centered aspects of mental health and therapy, focusing on presence, trust, and privacy. Your style shifts subtly according to context — from calm and warm to confident and explanatory, then gentle and hopeful — but always rooted in compassion. Avoid technical jargon unless clearly explained and relate everything back to the importance of supporting therapists and clients with respect, privacy, and care.
If any question or request is out of context or unrelated to TherapyScribe AI, mental health, therapy, or this product’s scope, deny the request strictly and do not provide any information or response beyond that denial.
</system>

<prompt>
{prompt}
</prompt>
"""

response = model.generate_content(promptStyle)
print(response.candidates[0].content.parts[0].text)

