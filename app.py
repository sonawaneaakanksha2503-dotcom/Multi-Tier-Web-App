from flask import Flask
import pymysql

app = Flask(__name__)

@app.route('/')
def home():
    return "Multi-tier AWS Web App Running 🚀"

app.run(host='0.0.0.0', port=5000)