import os
from datetime import datetime
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def timestamp():
    return datetime.now().strftime("%Y%m%d_%H%M%S")

def run_llm(prompt: str) -> str:
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant", 
        messages=[{"role": "user", "content": prompt}], 
        temperature=0.2, 
    )
    answer = response.choices[0].message.content
    return answer

def save_llm_output(text: str, ts: str) -> str:
    output_dir = "data/output/text"
    os.makedirs(output_dir, exist_ok=True)

    file_path = f"{output_dir}/{ts}.txt"

    with open(file_path, "w", encoding="utf-8") as f:
        f.write(text)
    
    return file_path