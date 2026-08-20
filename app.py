from flask import Flask, render_template, request, jsonify
import re

app = Flask(__name__)

RESPONSES = {
    "greeting": "Hello! 👋 Welcome to SmartBot. How can I help you today?",
    "hours": "Our support is available 24/7 through this chatbot.",
    "products": "We offer software, education, and technology solutions. Ask me about a specific service.",
    "pricing": "Our pricing depends on the service you choose. Please contact the sales team for a personalized quote.",
    "contact": "You can contact our support team through support@example.com.",
    "internship": "We provide learning and internship-related information. Please share the area you are interested in.",
    "thanks": "You're welcome! 😊 Is there anything else I can help you with?",
    "bye": "Goodbye! Have a great day! 👋"
}

PATTERNS = {
    "greeting": [r"\bhi\b", r"\bhello\b", r"\bhey\b", r"good morning", r"good evening"],
    "hours": [r"opening hours", r"working hours", r"business hours", r"when are you open"],
    "products": [r"product", r"products", r"services", r"what do you offer"],
    "pricing": [r"price", r"pricing", r"cost", r"how much"],
    "contact": [r"contact", r"email", r"support", r"customer care"],
    "internship": [r"internship", r"intern", r"training", r"career"],
    "thanks": [r"thank", r"thanks", r"thx"],
    "bye": [r"\bbye\b", r"goodbye", r"see you"]
}

def get_response(message):
    text = message.lower().strip()

    for intent, patterns in PATTERNS.items():
        for pattern in patterns:
            if re.search(pattern, text):
                return RESPONSES[intent]

    return (
        "I'm sorry, I don't have a predefined answer for that yet. "
        "Try asking about our products, pricing, support, working hours, or internships."
    )

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    message = str(data.get("message", "")).strip()

    if not message:
        return jsonify({"response": "Please type a message first."}), 400

    return jsonify({"response": get_response(message)})

@app.route("/health")
def health():
    return jsonify({"status": "ok", "service": "SmartBot"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
