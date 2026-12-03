from flask import Flask, request, jsonify
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)

@app.route('/api/submit', methods=['POST'])
def submit():
    data = request.get_json() or request.form
    name = data.get('name', 'N/A')
    email = data.get('email', 'N/A')
    
    return jsonify({
        "message": "Data received successfully by Flask backend!",
        "received_data": {
            "name": name,
            "email": email
        }
    }), 200

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)