from flask import Flask, jsonify, request
from flask_cors import CORS
import json
import os

app = Flask(__name__)
CORS(app)

DATA_FILE = 'data.json'

# Initialize data file if it doesn't exist
if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, 'w') as f:
        json.dump([], f)

def read_data():
    with open(DATA_FILE, 'r') as f:
        from flask import Flask, jsonify, request
import json

app = Flask(__name__)

DATA_FILE = 'data.json'

# Load data
def load_data():
    try:
        with open(DATA_FILE) as f:
            return json.load(f)
    except FileNotFoundError:
        return []

# Save data
def save_data(data):
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=2)

@app.route('/api/notes', methods=['GET'])
def get_notes():
    return jsonify(load_data())

@app.route('/api/notes', methods=['POST'])
def add_note():
    note = request.json
    data = load_data()
    data.append(note)
    save_data(data)
    return jsonify(note), 201

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

