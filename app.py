
from flask import Flask, render_template, request, jsonify
import datetime
import urllib.parse

app = Flask(__name__)

@app.get("/")
def home():
    return render_template("index.html")

@app.post("/api/command")
def command():
    data = request.get_json(silent=True) or {}
    text = (data.get("command") or "").strip()
    lower = text.lower()

    if not lower:
        return jsonify({"reply": "Please say or type a command.", "action": None})

    if any(x in lower for x in ["hello", "hi", "hey"]):
        return jsonify({"reply": "Hello! I am your Voice-Controlled Assistant. How can I help you?", "action": None})

    if "time" in lower:
        return jsonify({"reply": "The current time is " + datetime.datetime.now().strftime("%I:%M %p"), "action": None})

    if "date" in lower or "today" in lower:
        return jsonify({"reply": "Today is " + datetime.datetime.now().strftime("%d %B %Y"), "action": None})

    if "linkedin" in lower:
        return jsonify({"reply": "Opening LinkedIn.", "action": "https://www.linkedin.com"})

    if "github" in lower:
        return jsonify({"reply": "Opening GitHub.", "action": "https://github.com"})

    if "youtube" in lower:
        return jsonify({"reply": "Opening YouTube.", "action": "https://www.youtube.com"})

    if "google" in lower:
        return jsonify({"reply": "Opening Google.", "action": "https://www.google.com"})

    if "weather" in lower:
        return jsonify({"reply": "Opening today's weather.", "action": "https://www.google.com/search?q=weather+today"})

    if lower.startswith("search "):
        query = text[7:].strip()
        if query:
            url = "https://www.google.com/search?q=" + urllib.parse.quote_plus(query)
            return jsonify({"reply": f"Searching for {query}.", "action": url})

    if "calculator" in lower:
        return jsonify({"reply": "On a phone or tablet, you can use your device calculator. On a computer, the browser calculator can be used.", "action": "https://www.google.com/search?q=calculator"})

    if any(x in lower for x in ["exit", "quit", "goodbye", "stop"]):
        return jsonify({"reply": "Goodbye! Have a great day.", "action": None})

    return jsonify({
        "reply": "I can open Google, YouTube, LinkedIn, GitHub, weather, calculator, tell the time/date, or search the web.",
        "action": None
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
