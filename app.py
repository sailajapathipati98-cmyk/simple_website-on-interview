from flask import Flask, render_template_string, request, redirect, session
import sqlite3
import random
import re

app = Flask(__name__)
app.secret_key = "secretkey"

# ---------------- DATABASE ----------------
def init_db():
    conn = sqlite3.connect("interview.db")
    c = conn.cursor()
    c.execute("""
    CREATE TABLE IF NOT EXISTS candidates(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT,
        phone TEXT,
        gender TEXT,
        age INTEGER,
        role TEXT,
        score INTEGER
    )
    """)
    conn.commit()
    conn.close()

init_db()

# ---------------- QUESTIONS ----------------
questions_data = {

    "Python Developer": [
        "What is Python and why is it popular?",
        "Explain OOP concepts in Python.",
        "What is Flask and how does it work?",
        "What are decorators in Python?",
        "Difference between list and tuple?",
        "What is exception handling?",
        "Explain lambda functions.",
        "What is list comprehension?"
    ],

    "Java Developer": [
        "What is JVM?",
        "Explain OOP concepts in Java.",
        "What is multithreading?",
        "Difference between JDK, JRE and JVM?",
        "What is inheritance?",
        "What are Java collections?",
        "Explain method overloading.",
        "What is abstraction?"
    ],

    "Frontend Developer": [
        "What is HTML, CSS and JavaScript?",
        "What is responsive design?",
        "Difference between inline and block elements?",
        "What is DOM?",
        "What is Bootstrap?",
        "Explain Flexbox or Grid.",
        "What is CSS media query?",
        "What is event handling in JS?"
    ],

    "Backend Developer": [
        "What is REST API?",
        "What is database normalization?",
        "Difference between SQL and NoSQL?",
        "What is authentication?",
        "Explain MVC architecture.",
        "What is session management?",
        "What is JWT?",
        "Explain API endpoints."
    ],

    "Data Analyst": [
        "What is data cleaning?",
        "What is pandas?",
        "Difference between mean and median?",
        "What is data visualization?",
        "Explain SQL joins.",
        "What is Excel pivot table?",
        "What is data wrangling?",
        "Explain correlation."
    ],

    "Data Scientist": [
        "What is machine learning?",
        "Difference between supervised and unsupervised learning?",
        "What is overfitting?",
        "Explain regression.",
        "What is classification?",
        "What is feature engineering?",
        "What is cross validation?",
        "Explain training vs testing data."
    ],

    "Cyber Security": [
        "What is encryption?",
        "Difference between HTTP and HTTPS?",
        "What is SQL injection?",
        "Explain phishing attack.",
        "What is firewall?",
        "What is ethical hacking?",
        "What is malware?",
        "Explain two factor authentication."
    ],

    "HR Interview": [
        "Tell me about yourself.",
        "Why should we hire you?",
        "What are your strengths?",
        "What are your weaknesses?",
        "Where do you see yourself in 5 years?",
        "Why do you want to join our company?",
        "Tell me about a challenge you faced.",
        "What motivates you?"
    ]
}

# ---------------- LOGIN PAGE ----------------
@app.route("/", methods=["GET", "POST"])
def login():

    error = ""

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        phone = request.form["phone"]
        age = request.form["age"]

        # -------- VALIDATIONS --------
        if not re.match(r"^[A-Za-z ]+$", name):
            error = "Invalid Name. Only letters allowed."

        elif not re.match(r"^[\w\.-]+@[\w\.-]+\.\w+$", email):
            error = "Invalid Email Format."

        elif not re.match(r"^\d{10}$", phone):
            error = "Phone number must be 10 digits."

        elif int(age) < 18:
            error = "Age must be 18 or above."

        else:
            session["name"] = name
            session["email"] = email
            session["phone"] = phone
            session["gender"] = request.form["gender"]
            session["age"] = age
            session["role"] = request.form["role"]

            session["score"] = 0
            session["qno"] = 0

            # -------- RANDOM QUESTIONS --------
            role = session["role"]
            session["questions"] = random.sample(questions_data[role], 6)

            return redirect("/interview")

    return render_template_string("""
    <html>
    <head>
    <title>AI Interview Login</title>
    <style>
    body{
        background: linear-gradient(to right,#ff758c,#ff7eb3,#65c7f7,#9cecfb);
        font-family: Arial;
        text-align:center;
    }
    form{
        background:white;
        padding:20px;
        margin:100px auto;
        width:350px;
        border-radius:15px;
    }
    input,select{
        width:90%;
        padding:8px;
        margin:5px;
    }
    button{
        padding:10px;
        background:#ff4b2b;
        color:white;
        border:none;
        border-radius:5px;
        width:100%;
    }
    .error{
        color:red;
        font-weight:bold;
    }
    </style>
    </head>
    <body>

    <form method="POST">
    <h2>AI Interview System</h2>

    {% if error %}
    <p class="error">{{error}}</p>
    {% endif %}

    <input name="name" placeholder="Full Name" required><br>
    <input name="email" placeholder="Email" required><br>
    <input name="phone" placeholder="Phone Number" required><br>

    <select name="gender">
        <option>Male</option>
        <option>Female</option>
    </select><br>

    <input name="age" type="number" placeholder="Age" required><br>

    <select name="role">
        {% for r in roles %}
        <option>{{r}}</option>
        {% endfor %}
    </select><br><br>

    <button>Start Interview</button>
    </form>
    </body>
    </html>
    """, roles=questions_data.keys(), error=error)

# ---------------- INTERVIEW ----------------
@app.route("/interview", methods=["GET","POST"])
def interview():

    questions = session["questions"]

    if request.method == "POST":
        answer = request.form["answer"]

        if len(answer) > 20:
            session["score"] += 1

        session["qno"] += 1

    if session["qno"] >= len(questions):
        return redirect("/result")

    question = questions[session["qno"]]

    return render_template_string("""
    <html>
    <head>
    <script>
    var timeLeft = 30;
    function countdown(){
        if(timeLeft <= 0){
            document.getElementById("form").submit();
        }
        document.getElementById("timer").innerHTML = timeLeft;
        timeLeft--;
    }
    setInterval(countdown,1000);
    </script>

    <style>
    body{
        background:linear-gradient(to right,#43cea2,#185a9d);
        color:white;
        text-align:center;
        font-family:Arial;
    }
    textarea{
        width:60%;
        height:100px;
    }
    button{
        padding:10px;
        background:#ff9800;
        border:none;
        color:white;
    }
    </style>
    </head>

    <body>

    <h2>Question {{qno+1}}</h2>
    <h3>{{question}}</h3>

    <p>Time Left: <span id="timer">30</span> seconds</p>

    <form method="POST" id="form">
    <textarea name="answer" required></textarea><br><br>
    <button>Submit</button>
    </form>

    </body>
    </html>
    """, question=question, qno=session["qno"])

# ---------------- RESULT ----------------
@app.route("/result")
def result():

    score = session["score"]
    status = "SELECTED 🎉" if score >= 3 else "NOT SELECTED ❌"

    conn = sqlite3.connect("interview.db")
    c = conn.cursor()

    c.execute("INSERT INTO candidates(name,email,phone,gender,age,role,score) VALUES(?,?,?,?,?,?,?)",
              (session["name"],session["email"],session["phone"],session["gender"],session["age"],session["role"],score))

    conn.commit()
    conn.close()

    fake_sms = f"Message sent to {session['phone']}: Dear {session['name']}, You are {status} for {session['role']} role."

    return f"""
    <html>
    <body style='background:linear-gradient(to right,#ff9966,#ff5e62);text-align:center;color:white;font-family:Arial;'>
    <h1>Interview Completed</h1>
    <h2>Your Score: {score}/6</h2>
    <h2>Status: {status}</h2>
    <p>{fake_sms}</p>
    <br><a href="/">Go Home</a>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(debug=True)