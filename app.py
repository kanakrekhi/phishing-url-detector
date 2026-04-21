from flask import Flask, render_template, request
import re

app = Flask(__name__)

def check_url(url):
    score = 0
    result = []

    # HTTPS check
    if url.startswith("https://"):
        result.append("✅ Uses HTTPS")
    else:
        result.append("⚠️ Not using HTTPS")
        score += 1

    # IP check
    ip_pattern = r'http[s]?://\d+\.\d+\.\d+\.\d+'
    if re.match(ip_pattern, url):
        result.append("⚠️ Contains IP address")
        score += 2
    else:
        result.append("✅ No IP address")

    # Keyword check
    suspicious_words = ["login", "verify", "update", "bank", "secure", "account"]
    for word in suspicious_words:
        if word in url.lower():
            result.append(f"⚠️ Found keyword: {word}")
            score += 1

    # Final result
    if score == 0:
        final = "SAFE"
    elif score <= 2:
        final = "SUSPICIOUS"
    else:
        final = "PHISHING"

    return result, final


@app.route("/", methods=["GET", "POST"])
def home():
    output = None
    final = None

    if request.method == "POST":
        url = request.form["url"]
        output, final = check_url(url)

    return render_template("index.html", output=output, final=final)


if __name__ == "__main__":
    app.run(debug=True)