from dotenv import load_dotenv
import os
load_dotenv()

print("GOOGLE key loaded:", bool(os.getenv("GOOGLE_API_KEY")))
print("GROQ key loaded:  ", bool(os.getenv("GROQ_API_KEY")))
print("GEMINI_MODEL:     ", os.getenv("GEMINI_MODEL"))
print("-" * 40)

# Test Gemini
from google import genai
client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))
for model in ["gemini-3.5-flash-lite", "gemini-3.5-flash", "gemini-2.5-flash"]:
    try:
        r = client.models.generate_content(model=model, contents="Say hello in one word")
        print(f"GEMINI {model}: OK ->", r.text.strip())
    except Exception as e:
        print(f"GEMINI {model}: FAILED ->", str(e)[:300])

print("-" * 40)

# Test Groq
try:
    import litellm
    r = litellm.completion(
        model="groq/llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": "Say hello in one word"}],
        api_key=os.getenv("GROQ_API_KEY"),
    )
    print("GROQ: OK ->", r.choices[0].message.content.strip())
except Exception as e:
    print("GROQ: FAILED ->", str(e)[:300])