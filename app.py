from flask import Flask, render_template, url_for
import subprocess
import threading
import sys
import os

app = Flask(__name__)

def run_tetra():
    # Absolute path to tetra.py
    script_path = os.path.join(os.path.dirname(__file__), "tetra.py")
    subprocess.Popen([sys.executable, script_path])

@app.route('/')
def index():
    # Pass the logo and flowchart URLs to the template
    logo_url = url_for('static', filename='suranawhite.png')
    flowchart_url = url_for('static', filename='waste_classifier_simple_flow.png')
    return render_template('index.html', logo_url=logo_url, flowchart_url=flowchart_url)

@app.route('/start')
def start_classifier():
    threading.Thread(target=run_tetra, daemon=True).start()
    return "Classifier Started!"

if __name__ == "__main__":
    app.run(debug=True)
