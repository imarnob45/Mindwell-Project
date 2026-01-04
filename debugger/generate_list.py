from google import genai
from config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)

print("--- COPY EVERYTHING BELOW THIS LINE ---")
print("FALLBACK_MODELS = [")

try:
    # We simply list everything and filter by name string
    for m in client.models.list():
        # Clean the name
        name = m.name.replace('models/', '')
        
        # Only print it if it looks like a Gemini model
        if "gemini" in name:
            print(f'    "{name}",')
            
except Exception as e:
    print(f"# Error getting models: {e}")

print('    "gemini-1.5-flash",') # Always add standard backup
print("]")
print("---------------------------------------")