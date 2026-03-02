from flask import Flask, render_template, request
import pickle
import re

app = Flask(__name__)

vectorizer = pickle.load(open("vectorizer_updated1.pkl", "rb"))
model = pickle.load(open("phishing_updated1.pkl", "rb"))


@app.route("/", methods=["GET", "POST"])
def html():
    result = ""

    if request.method == "POST":
        url = request.form.get("url")

        if not url:
            result = "❌ Please enter a valid URL"
            return render_template("html.html", predict=result)

        cleaned_url = re.sub(r'^https?://(www\.)?', '', url.lower())

        features = vectorizer.transform([cleaned_url])
        pred = model.predict(features)[0]

        if pred == 1 or pred == "bad":
            result = "🚨 This is a Phishing Website !!"
        elif pred == 0 or pred == "good":
            result = "✅ This is a Legitimate Website (Secure)"
        else:
            result = "⚠️ Unable to classify the website"

        return render_template("html.html", predict=result)

    return render_template("html.html")


if __name__ == "__main__":
    app.run(debug=True)
