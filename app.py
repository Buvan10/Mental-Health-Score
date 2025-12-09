from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Route for the landing page (User details)
@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        name = request.form.get('name')
        age = request.form.get('age')
        gender = request.form.get('gender')
        # Pass details to the quiz page via query parameters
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
        
        # Q7 is now a string identifier (normal, underweight, overweight, obese)
        q7_str = request.form.get('q7')
        
        # Map Q7 string to score
        q7_score_map = {
            'normal': 0,
            'underweight': 1,
            'overweight': 1,
            'obese': 2
        }
        q7 = q7_score_map.get(q7_str, 0) # Default to 0 if missing

    except (ValueError, TypeError):
        return "Error in form data", 400

    total_score = q1 + q2 + q3 + q4 + q5 + q6 + q7

    # Determine Stress Category and Color
    if total_score <= 6:
        category = "Good Mental Health"
        color_class = "green"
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
    tips = [] 

    # --- Physical Activity Check (Q4) ---
    # Q4: Yes=0, No=2.
    if q4 == 2:
        tips.append({
            "title": "Yoga & Physical Activity Tips",
            "icon": "🧘", 
            "tip_list": [
                "Do 10–15 minutes of slow stretching with deep breathing daily.",
                "Practice 8–12 rounds of Surya Namaskar every morning.",
                "Walk briskly for 20–30 minutes at least 5 days a week.",
                "Try relaxation yoga before bedtime for better sleep.",
                "Join group yoga or outdoor exercise for emotional support."
            ]
        })

    # --- Diet Plan Check (Q7) ---
    if q7_str == 'underweight':
        tips.append({
            "title": "Diet Plan: Underweight – Improve Nutrition",
            "icon": "🍎",
            "tip_list": [
                "Eat 5–6 meals per day.",
                "Add nuts, milk, oils for healthy calories.",
                "Increase protein intake.",
                "Do strength-building exercise.",
                "Avoid junk-food weight gain."
            ]
        })
    elif q7_str == 'overweight':
        tips.append({
            "title": "Diet Plan: Overweight – Control Weight",
            "icon": "⚖️",
            "tip_list": [
                "Reduce portion size.",
                "Choose whole foods over refined carbs.",
                "Increase fiber intake.",
                "Avoid sugary drinks & late eating.",
                "Walk 30–40 minutes daily."
            ]
        })
    elif q7_str == 'obese':
        tips.append({
            "title": "Diet Plan: Obese – Improve Health",
            "icon": "🥗",
            "tip_list": [
                "Eat at fixed meal times.",
                "Fill half the plate with vegetables.",
                "Avoid ultra-processed foods.",
                "Drink plenty of water.",
                "Combine diet with daily exercise."
            ]
        })

    # --- Smoker Check (Q5) ---
    if q5 == 2:
        tips.append({
            "title": "Tips to Quit Smoking",
            "icon": "🚭",
            "tip_list": [
                "Reduce your daily cigarette count slowly instead of stopping suddenly.",
                "Delay your first cigarette each morning.",
                "Replace smoking urges with water, chewing gum, or deep breathing.",
                "Use nicotine gum or patches if needed."
            ]
        })

    # --- Alcohol Check (Q6) ---
    if q6 >= 2:
        tips.append({
            "title": "Tips for Managing Alcohol Consumption",
            "icon": "🍷",
            "tip_list": [
                "Set a realistic drinking limit & track your drinks in a diary.",
                "Alternate each alcoholic drink with water or a non-alcoholic beverage.",
                "Include at least 2–3 alcohol-free days per week (or try a “dry month”).",
                "Consider structured programs.",
                "Improve sleep, stay active, seek emotional support, and manage stress."
            ]
        })

    # --- Sleep Tips ---
    # Only if score > 6
    if total_score > 6:
        tips.append({
            "title": "Tips to Improve Sleep Schedule",
            "icon": "😴",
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

if __name__ == '__main__':
    app.run(debug=True)
