
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
    <head>
        <title>Virtual Air Canvas</title>
        <style>
            body {
                background: linear-gradient(135deg, #17133d, #30246b);
                color: white;
                font-family: Arial;
                text-align: center;
                padding: 100px 20px;
            }
        </style>
    </head>
    <body>
        <h1>Virtual Air Canvas</h1>
        <h2>AI-Based Hand Gesture Drawing Application</h2>
        <p>Welcome to Virtual Air Canvas!</p>
        <p>Application is running successfully.</p>
    </body>
    </html>
    """

@app.route("/health")
def health():
    return jsonify({"status": "success"})

