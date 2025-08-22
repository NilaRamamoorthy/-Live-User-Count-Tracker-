from flask import Flask, render_template, jsonify
import random

app = Flask(__name__)

# Start with a random base count
user_count = 100

@app.route("/")
def index():
    return render_template("index.html", title="Live User Count Tracker")

@app.route("/api/users/count")
def get_user_count():
    global user_count
    # Simulate live increase randomly
    user_count += random.choice([0, 1])  
    return jsonify({"count": user_count})

if __name__ == "__main__":
    app.run(debug=False)
