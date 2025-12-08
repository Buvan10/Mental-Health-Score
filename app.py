from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Route for the landing page (User details)
@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        name = request.form.get('name')
        age = request.form.get('age')
        gender = request.form.get('gender')
        # Pass details to the quiz page via query parameters or simple args
        return redirect(url_for('quiz', name=name, age=age, gender=gender))
    return render_template('index.html')

# Route for the quiz questions
@app.route('/quiz')
def quiz():
    name = request.args.get('name')
    age = request.args.get('age')
    gender = request.args.get('gender')
    return render_template('quiz.html', name=name, age=age, gender=gender)

# Route to calculate results
@app.route('/result', methods=['POST'])
def result():
    name = request.form.get('name')
    
    # Retrieve scores from form
    try:
        q1 = int(request.form.get('q1'))
        q2 = int(request.form.get('q2'))
        q3 = int(request.form.get('q3'))
        q4 = int(request.form.get('q4'))
        q5 = int(request.form.get('q5'))
        q6 = int(request.form.get('q6'))
        q7 = int(request.form.get('q7'))
    except (ValueError, TypeError):
        return "Error in form data", 400

    total_score = q1 + q2 + q3 + q4 + q5 + q6 + q7

    # Determine Stress Category and Color
    if total_score <= 6:
        category = "Good Mental Health"
        color_class = "green"
        # Custom encouraging message for low score
        message = f"Congratulations {name}! You're going on the right track and keep it up."
    elif 7 <= total_score <= 12:
        category = "Moderate Risk"
        color_class = "orange"
        message = f"Hello {name}, based on your answers, here is your stress profile."
    else:  # > 12
        category = "High Risk"
        color_class = "red"
        message = f"Hello {name}, based on your answers, here is your stress profile."

    # Identify needed tips
    tips = [] # List of dicts

    # Smoker Check: Q5 (0=No, 1=Quit, 2=Yes)
    # Shown regardless of score if user is a smoker
    if q5 == 2:
        tips.append({
            "title": "Tips to Quit Smoking",
            "tip_list": [
                "Reduce your daily cigarette count slowly instead of stopping suddenly.",
                "Delay your first cigarette each morning.",
                "Replace smoking urges with water, chewing gum, or deep breathing.",
                "Use nicotine gum or patches if needed."
            ]
        })

    # Alcohol Check: Q6 (0=Never, 1=1-3, 2=4-7, 2=>7)
    # Shown regardless of score if consumption is high (>= 2)
    if q6 >= 2:
        tips.append({
            "title": "Tips for Managing Alcohol Consumption",
            "tip_list": [
                "Set a realistic drinking limit & track your drinks in a diary.",
                "Alternate each alcoholic drink with water or a non-alcoholic beverage.",
                "Include at least 2–3 alcohol-free days per week (or try a “dry month”).",
                "Consider structured programs (self-control training, therapy, peer support).",
                "Improve sleep, stay active, seek emotional support, and manage stress through healthy habits."
            ]
        })

    # Sleep Tips: 
    # Logic: "no need to give any other tips unless it is based on drinking or smoking" IF score < 6.
    # So we only include Sleep tips if score > 6.
    if total_score > 6:
        tips.append({
            "title": "Tips to Improve Sleep Schedule",
            "tip_list": [
                "Stick to a consistent sleep schedule, even on weekends.",
                "Create a relaxing bedtime routine to wind down.",
                "Limit exposure to screens (phones, computers) before bed.",
                "Avoid heavy meals, caffeine, and alcohol close to bedtime.",
                "Ensure your bedroom is dark, quiet, and cool."
            ]
        })

    return render_template('result.html', 
                           name=name, 
                           score=total_score, 
                           category=category, 
                           color_class=color_class, 
                           tips=tips,
                           message=message)

from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

if __name__ == "__main__":
    app.run()

