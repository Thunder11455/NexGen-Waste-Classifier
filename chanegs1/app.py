from flask import Flask, render_template, url_for
import subprocess
import threading

app = Flask(__name__)

def run_tetra():
    subprocess.run(["python", "tetra.py"])

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/start')
def start_classifier():
    threading.Thread(target=run_tetra).start()
    return "Classifier Started!"

if __name__ == "__main__":
    app.run(debug=True)
