from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>My Flask App</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                text-align: center;
                margin-top: 100px;
                background-color: #f4f4f4;
            }
            h1 {
                color: #007BFF;
            }
            button {
                background-color: green;
                color: white;
                padding: 10px 20px;
                border: none;
                cursor: pointer;
                font-size: 16px;
            }
            button:hover {
                background-color: darkgreen;
            }
        </style>
    </head>
    <body>

        <h1>Welcome to My Flask Website</h1>
        <p>This is a simple Flask application.</p>

        <button onclick="showMessage()">Click Me</button>

        <p id="message"></p>

        <script>
            function showMessage() {
                document.getElementById("message").innerHTML =
                "Hello! Flask is running successfully.";
            }
        </script>

    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
