from flask import Flask, render_template, request, jsonify
from chatbot_logic import get_bot_response
import sqlite3

app = Flask(__name__)

# Initialize database
def init_db():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS chats (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_message TEXT,
                    bot_response TEXT
                )''')
    conn.commit()
    conn.close()

# Save chat messages
def save_chat(user_msg, bot_msg):
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute("INSERT INTO chats (user_message, bot_response) VALUES (?, ?)", (user_msg, bot_msg))
    conn.commit()
    conn.close()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/get', methods=['POST'])
def get_message():
    user_msg = request.form['msg']
    bot_msg = get_bot_response(user_msg)
    save_chat(user_msg, bot_msg)
    return jsonify({'response': bot_msg})

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
