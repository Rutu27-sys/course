from flask import Flask, request, jsonify
import os

app = Flask(__name__)

positive_words = ["love", "amazing", "fantastic", "great", "good", "awesome"]
negative_words = ["hate", "terrible", "bad", "worst", "awful"]

@app.route("/")
def home():
    return "Sentiment Analysis API is running."

@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()
        text = data["text"].lower()

        score = 0

        for word in positive_words:
            if word in text:
                score += 1

        for word in negative_words:
            if word in text:
                score -= 1

        sentiment = "Positive" if score >= 0 else "Negative"

        return jsonify({
            "input": text,
            "sentiment": sentiment
        })

    except Exception as e:
        return jsonify({"error": str(e)})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)