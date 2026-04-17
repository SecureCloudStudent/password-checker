from flask import Flask, render_template, request
import random
import string

app = Flask(__name__)

def check_password(password):
    score = 0

    if len(password) >= 8:
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(c.islower() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c in "!@#$%^&*" for c in password):
        score += 1

    if score <= 2:
        return "❌ ضعيفة"
    elif score <= 4:
        return "⚠️ متوسطة"
    else:
        return "✅ قوية"

def generate_password():
    chars = string.ascii_letters + string.digits + "!@#$%"
    return ''.join(random.choice(chars) for _ in range(10))

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    password = ""

    if request.method == "POST":
        if "generate" in request.form:
            password = generate_password()
            result = "✨ تم توليد كلمة قوية"
        else:
            password = request.form.get("password")
            result = check_password(password)

    return render_template("index.html", result=result, password=password)

if __name__ == "__main__":
    app.run(debug=True)
    