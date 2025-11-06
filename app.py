from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def home():
    message = os.getenv('APP_MESSAGE', 'Hello from Flask!')
    return f"<h2>{message}</h2>"

@app.route('/health')
def health():
    health_status = os.getenv('APP_HEALTH', 'Healthy')
    return f"<p>Application Health: {health_status}</p>"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
