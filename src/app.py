from flask import Flask, render_template, request

app = Flask(__name__)

def predict_risk(text):
    text = text.lower()
    # Simple Rule-Based Logic
    if any(word in text for word in ['fire', 'spark', 'explosion', 'gas', 'leak', 'fall', 'collapse', 'wire']):
        return "CRITICAL (Stop Work)"
    elif any(word in text for word in ['helmet', 'gloves', 'glasses', 'warning', 'trip', 'slip']):
        return "MEDIUM (Caution)"
    else:
        return "LOW (Monitor)"

@app.route('/', methods=['GET', 'POST'])
def home():
    prediction = None
    user_text = ""
    
    if request.method == 'POST':
        user_text = request.form['report_text']
        prediction = predict_risk(user_text)
        
    return render_template('dashboard.html', prediction=prediction, user_input=user_text)

if __name__ == '__main__':
    app.run(debug=True, port=5001)