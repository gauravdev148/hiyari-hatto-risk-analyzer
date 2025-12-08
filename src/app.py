from flask import Flask, render_template, request
from textblob import TextBlob
import pandas as pd

# Initialize Flask App
app = Flask(__name__)

# --- THE AI BRAIN (Simple Logic for Demo) ---
def predict_risk(text):
    """
    Analyzes text and returns a Risk Level.
    In a real app, this would load your sklearn model.
    """
    text = text.lower()
    
    # Keyword-based Logic (Rule-based AI)
    if any(word in text for word in ['fire', 'explosion', 'gas', 'leak', 'fall', 'collapse']):
        return "HIGH RISK 🔴"
    elif any(word in text for word in ['helmet', 'gloves', 'glasses', 'warning', 'trip']):
        return "MEDIUM RISK 🟡"
    else:
        return "LOW RISK 🟢"

# --- ROUTE ---
@app.route('/', methods=['GET', 'POST'])
def home():
    prediction = None
    user_text = None
    
    if request.method == 'POST':
        # 1. Get text from the HTML form
        user_text = request.form['report_text']
        
        # 2. Feed it to the AI Brain
        prediction = predict_risk(user_text)
        
    return render_template('dashboard.html', prediction=prediction, user_input=user_text)

if __name__ == '__main__':
    app.run(debug=True, port=5001)