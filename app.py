from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()

    if not data or "message" not in data:
        return jsonify({"reply": "No message received"}), 400

    user_message = data["message"].lower()

    if "hi" in user_message or "hello" in user_message:
        reply = "Hello! 😊 How can I help you?"
    elif "admission" in user_message:
        reply = "Admissions are open. Please visit the college office."
    elif "courses" in user_message:
        reply = "We offer BCA, BTech, MCA and MBA."
    else:
        reply = "Sorry, I didn't understand that."

    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)
