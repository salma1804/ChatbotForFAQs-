# ============================================================
# app.py — The Flask web server
#
# Flask is a lightweight Python web framework.
# It does two things here:
#   1. Serves the HTML chat page when you open the browser
#   2. Exposes an API endpoint (/chat) that the frontend
#      calls every time the user sends a message
#
# To run:  python3 app.py
# Then open: http://localhost:5000
# ============================================================

from flask import Flask, request, jsonify, render_template
from nlp_engine import find_best_match
from faqs import FAQS

app = Flask(__name__)


# ============================================================
# Route 1: GET /
# Serves the chat UI page (templates/index.html)
# ============================================================
@app.route('/')
def index():
    return render_template('index.html')


# ============================================================
# Route 2: POST /chat
# This is the API the frontend JavaScript calls.
#
# The frontend sends:    { "message": "How do I apply?" }
# This function returns: { "answer": "...", "matched_faq": "...", "score": 0.65 }
# ============================================================
@app.route('/chat', methods=['POST'])
def chat():
    # Get the JSON body from the request
    data = request.get_json()

    if not data or 'message' not in data:
        return jsonify({"error": "No message provided"}), 400

    user_message = data['message'].strip()

    if not user_message:
        return jsonify({"answer": "Please type something!", "matched": False})

    # Call the NLP engine to find the best matching FAQ
    result = find_best_match(user_message)

    return jsonify({
        "answer":      result["answer"],
        "matched_faq": result["question"],   # which FAQ was matched
        "score":       result["score"],      # confidence score
        "matched":     result["matched"],    # True/False
    })


# ============================================================
# Route 3: GET /faqs
# Returns all FAQs as JSON — used to populate the
# "Suggested Questions" sidebar in the UI
# ============================================================
@app.route('/faqs')
def get_faqs():
    questions = [faq['question'] for faq in FAQS]
    return jsonify({"questions": questions})


# ============================================================
# Start the server
# debug=True → auto-reloads when you save the file (handy!)
# ============================================================
if __name__ == '__main__':
    print("\n🤖 FAQ Chatbot is running!")
    print("   Open your browser at: http://localhost:5000\n")
    app.run(debug=True, port=5000)