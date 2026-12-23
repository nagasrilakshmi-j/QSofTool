from flask import Flask

app = Flask(__name__)

# Optional: Also shows the welcome message on the main home page (http://127.0.0)
@app.route('/')
@app.route('/welcome')
def startupMsg():
    return "<h1><center>Welcome to QSoftool-Ai utilities</center></h1>"

if __name__ == '__main__':
    app.run(debug=True)
