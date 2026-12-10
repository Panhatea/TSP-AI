from flask import Flask, render_template, request, jsonify
from chatbot import Chatbot
from database import save_chat, get_history, clear_history

app = Flask(__name__)
bot = Chatbot()


# Display the homepage
@app.route("/")
def home():
    return render_template("index.html")


# Process user messages
@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    message = data.get("message", "")

    if not isinstance(message, str) or not message.strip():
        return jsonify({"error": "Please enter a message."}), 400

    message = message.strip()

    # Generate AI response
    response = bot.get_response(message)

    # Save conversation
    save_chat(message, response)

    return jsonify({
        "message": message,
        "response": response
    })


# Retrieve conversation history
@app.route("/history", methods=["GET"])
def history():
    return jsonify(get_history())


# Clear conversation history
@app.route("/clear", methods=["POST"])
def clear():
    clear_history()

    return jsonify({
        "status": "success"
    })


# Start the application
if __name__ == "__main__":
    print("TSP AI is starting...")
    print("Open http://127.0.0.1:5000 in your browser.")

    app.run(debug=False, port=5000)