from dotenv import load_dotenv
import os

load_dotenv()

key = os.getenv("SERPER_API_KEY")

print("Loaded:", key[:5] + "*****")