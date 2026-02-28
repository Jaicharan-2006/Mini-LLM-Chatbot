from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from duckduckgo_search import DDGS
import requests
from bs4 import BeautifulSoup
from mini_llm_bot import get_answer
app = Flask(__name__, static_folder="static")
CORS(app)

# Serve frontend
@app.route("/")
def home():
    return send_from_directory(".", "index.html")

# -------- Web Search --------
def search_web(query):
    with DDGS() as ddgs:
        return list(ddgs.text(query, max_results=3))

# -------- Fetch Website Content --------
def fetch_text(url):
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
        }
        r = requests.get(url, headers=headers, timeout=5)
        soup = BeautifulSoup(r.text, "html.parser")
        return soup.get_text(strip=True)[:1200]
    except:
        return ""

# -------- Mini AI Summary --------
def mini_ai_summary(text):
    sentences = text.split(".")
    return ". ".join(sentences[:3])

# -------- Chat API --------
@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message")
    reply = get_answer(user_message)
    return jsonify({"reply": reply})

    if not results:
        return jsonify({"reply": "No results found."})

    content = fetch_text(results[0]["href"])
    answer = mini_ai_summary(content)

    return jsonify({"reply": answer})

# -------- Run Server --------
if __name__ == "__main__":
    app.run(debug=True)
