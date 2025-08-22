from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
        <head>
            <title>Mi Servidor Web</title>
        </head>
        <body>
            <h1>¡Hola mundo!</h1>
        </body>
    </html>
    """

if __name__ == "__main__":
    app.run(debug=True)
