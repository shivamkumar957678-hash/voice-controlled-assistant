from flask import Flask,render_template,jsonify,request
import urllib.parse
app=Flask(__name__)
sites={"linkedin":"https://www.linkedin.com/","youtube":"https://www.youtube.com/","google":"https://www.google.com/","github":"https://github.com/","instagram":"https://www.instagram.com/","facebook":"https://www.facebook.com/","weather":"https://www.google.com/search?q=weather+today"}
@app.get("/")
def home(): return render_template("index.html")
@app.post("/api/command")
def command():
    t=(request.get_json(silent=True) or {}).get("command","").strip(); l=t.lower()
    if not t:return jsonify(reply="Please say or type a command.",action=None)
    for n,u in sites.items():
        if n in l:return jsonify(reply=f"Opening {n.title()}.",action=u)
    if l.startswith("search "):
        q=t[7:].strip(); return jsonify(reply=f"Searching for {q}.",action="https://www.google.com/search?q="+urllib.parse.quote_plus(q))
    if "calculator" in l:return jsonify(reply="Opening calculator.",action="https://www.google.com/search?q=calculator")
    if "call " in l:return jsonify(reply="I can call a saved contact or a phone number using your device dialer.",action=None,client_action="call")
    if "time" in l:return jsonify(reply="I will use your device local time.",action=None,client_action="time")
    if "date" in l or "today" in l:return jsonify(reply="I will use your device local date.",action=None,client_action="date")
    return jsonify(reply="Try Google, YouTube, LinkedIn, Instagram, Facebook, GitHub, weather, time, date, search, or call.",action=None)
if __name__=="__main__": app.run(host="0.0.0.0",port=5000)
