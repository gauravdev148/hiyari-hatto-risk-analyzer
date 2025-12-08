from flask import Flask, render_template, request
from textblob import TextBlob

app = Flask(__name__)

# --- The "AI" Logic (Simulated Risk Model) ---
def analyze_risk(text):
    text = text.lower()
    score = 10  # Base risk
    category = "General Hazard"
    
    # 1. Detect Hazard Categories based on your Safety Diploma knowledge
    if any(x in text for x in ['height', 'scaffold', 'ladder', 'roof', 'fall']):
        score += 50
        category = "Work at Height (Fall Risk)"
    elif any(x in text for x in ['wire', 'electric', 'shock', 'volt', 'cable']):
        score += 40
        category = "Electrical Safety"
    elif any(x in text for x in ['chemical', 'gas', 'fume', 'acid', 'leak']):
        score += 60
        category = "Chemical/Hazardous Substances"
    elif any(x in text for x in ['trip', 'slip', 'floor', 'wet', 'oil']):
        score += 20
        category = "Slip/Trip Hazard"
    
    # 2. Detect Urgency
    if any(x in text for x in ['urgent', 'immediately', 'broken', 'spark', 'smoke']):
        score += 30

    # Cap score at 100
    if score > 100: score = 100
    
    # Determine Risk Level
    if score >= 80: level = "CRITICAL (Stop Work)"
    elif score >= 50: level = "HIGH (Immediate Action)"
    else: level = "MODERATE (Monitor)"
    
    return score, category, level

# --- Routes ---
@app.route('/', methods=['GET', 'POST'])
def home():
    result = None
    if request.method == 'POST':
        report_text = request.form['report']
        score, category, level = analyze_risk(report_text)
        
        # Sentiment Analysis (Bonus: Detect if worker is angry/scared)
        blob = TextBlob(report_text)
        sentiment = "Neutral"
        if blob.sentiment.polarity < -0.1: sentiment = "Negative/Concerned"
        
        result = {
            "text": report_text,
            "score": score,
            "category": category,
            "level": level,
            "sentiment": sentiment
        }
        
    return render_template('dashboard.html', result=result)

if __name__ == '__main__':
    app.run(debug=True, port=5001) # Running on port 5001 to avoid conflict