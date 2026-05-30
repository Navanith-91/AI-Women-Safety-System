from flask import Flask, render_template, redirect, url_for
import sys

sys.path.append('.')
from alert import send_alert

app = Flask(__name__, template_folder='../frontend')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/sos', methods=['POST'])
def sos():
    send_alert()
    return redirect(url_for('home'))

if __name__ == "__main__":
    app.run(debug=True)
