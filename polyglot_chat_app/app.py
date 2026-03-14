from flask import Flask, request, jsonify, render_template
from models import DataBase

app = Flask(__name__)
db = DataBase()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/users', methods=['POST'])
def create_user():
    data = request.json
    username = data.get('username')
    if not username:
        return jsonify({'error': 'Username required'}), 400
    user_id = db.add_user(username)
    return jsonify({'user_id': user_id})

@app.route('/api/messages', methods=['POST'])
def send_message():
    data = request.json
    user_id = data.get('user_id')
    content = data.get('content')
    if not user_id or not content:
        return jsonify({'error': 'User ID and content required'}), 400
    message_id = db.add_message(user_id, content)
    return jsonify({'message_id': message_id})

@app.route('/api/messages/<user_id>', methods=['GET'])
def get_messages(user_id):
    messages = db.get_messages(user_id)
    return jsonify(messages)

if __name__ == '__main__':
    app.run(debug=True)