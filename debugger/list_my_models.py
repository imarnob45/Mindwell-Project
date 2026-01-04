from google import genai
from config import GEMINI_API_KEY

print("--- Connecting to Google... ---")
try:
    client = genai.Client(api_key=GEMINI_API_KEY)
    
    print("\nAVAILABLE MODELS:")
    print("-----------------")
    
    # We just iterate and print the name. No complex filtering.
    for m in client.models.list():
        # The name usually comes as "models/gemini-..."
        print(f'"{m.name.replace("models/", "")}",')
            
    print("-----------------")
    print("Done. Copy the lines above into your FALLBACK_MODELS list.")
    
except Exception as e:
    print(f"Error: {e}")