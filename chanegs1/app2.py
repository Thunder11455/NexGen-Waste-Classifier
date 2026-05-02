from flask import Flask, render_template
import subprocess
import threading
import sys
import os

app = Flask(__name__)

def run_tetra():
    # Absolute path to tetra.py (adjust if needed)
    script_path = os.path.join(os.path.dirname(__file__), "tetra.py")
    
    # Run tetra.py in a separate process (non-blocking)
    subprocess.Popen([sys.executable, script_path])

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/start')
def start_classifier():
    # Start tetra.py in a separate thread
    threading.Thread(target=run_tetra, daemon=True).start()
    return "Classifier Started!"

if __name__ == "__main__":
    app.run(debug=True)
