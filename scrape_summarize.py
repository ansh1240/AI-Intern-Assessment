import requests
from bs4 import BeautifulSoup
import pandas as pd
import google.generativeai as genai
import os

# 1️ Gemini API key (read from env for safety)
api_key = os.getenv("GEMINI_API_KEY", "YOUR_GEMINI_API_KEY")
if api_key == "YOUR_GEMINI_API_KEY":
    print("Warning: GEMINI_API_KEY not set — Gemini calls will fail until you set it.")
genai.configure(api_key=api_key)  # configure with API key from env or placeholder

# 2️ Read URLs from a file (try urls.txt then fall back to index.csv)
def read_urls():
    # Prefer urls.txt for backward compatibility
    if os.path.exists("urls.txt"):
        with open("urls.txt", "r") as file:
            return [line.strip() for line in file if line.strip()]

    # Fallback: try to read index.csv (first column expected to contain URLs)
    if os.path.exists("index.csv"):
        try:
            df = pd.read_csv("index.csv", header=None)
            urls = df.iloc[:, 0].dropna().astype(str).str.strip().tolist()
            if urls:
                return urls
        except Exception:
            # If pandas fails (bad CSV), try plain text read
            with open("index.csv", "r") as file:
                return [line.strip() for line in file if line.strip()]

    # If neither file exists, raise a clear error
    raise FileNotFoundError("No 'urls.txt' or 'index.csv' found. Create one with one URL per line.")

urls = read_urls()

data = []

# 3️ Loop through each URL
for url in urls:
    print(f"Fetching: {url}")
    try:
        # Get webpage content
        res = requests.get(url, timeout=10)
        soup = BeautifulSoup(res.text, "html.parser")

        # Extract title and meta description
        title = soup.title.string if soup.title else "No title"
        desc = soup.find("meta", attrs={"name": "description"})
        description = desc["content"] if desc and "content" in desc.attrs else "No description"

    except Exception as e:
        print(f"Error fetching/parsing {url}: {e}")
        # Still append a row with the error and skip summary generation
        data.append({
            "url": url,
            "title": "",
            "description": "",
            "summary": f"FETCH_ERROR: {str(e)}"
        })
        continue

    # Try to generate a summary but don't let API errors drop the row
    summary = ""
    if api_key == "YOUR_GEMINI_API_KEY":
        summary = "GEMINI_API_KEY not set; summary skipped."
    else:
        try:
            prompt = f"Summarize this webpage in 2-3 lines:\nTitle: {title}\nDescription: {description}"
            model = genai.GenerativeModel("gemini-1.5-flash")
            summary = model.generate_content(prompt).text.strip()
        except Exception as e:
            # Capture API or generation errors in the summary field and continue
            print(f"Gemini summary error for {url}: {e}")
            summary = f"SUMMARY_ERROR: {str(e)}"

    data.append({
        "url": url,
        "title": title,
        "description": description,
        "summary": summary
    })

# 4️ Save all results in a CSV
df = pd.DataFrame(data)
df.to_csv("web_summary.csv", index=False)

print("\n Done! Results saved to 'web_summary.csv'")
