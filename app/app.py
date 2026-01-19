from flask import Flask, render_template, request, redirect, url_for
import requests
import os

app = Flask(__name__)
API_URL = os.getenv("API_URL", "http://api:5001")

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        feedback = request.form['feedback']
        author = request.form['author']
        requests.post(f"{API_URL}/feedback", data={'feedback': feedback, 'author': author})
        return redirect(url_for('index'))
    else:
        feedbacks = requests.get(f'{API_URL}/data').json()
        return render_template('index.html', feedback_entries=feedbacks)
    

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5002)