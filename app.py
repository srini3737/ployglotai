import os
import json
import requests
from flask import Flask, render_template, request, jsonify, redirect, url_for, session, flash
from dotenv import load_dotenv
import random # To simulate progress updates

load_dotenv()

app = Flask(__name__)
app.secret_key = 'your_super_secret_key_change_me'

# --- In-memory User Database (Expanded for Progress Tracking) ---
# In a real app, use a proper database (SQLite, PostgreSQL, etc.)
users = {
    "testuser": {
        "password": "123",
        "progress": {
            "words_learned": 25,
            "lessons_completed": 5,
            "chat_sessions": 12
        }
    }
}

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434/api/generate")

# --- Helper Function for AI Prompts ---
def get_ai_response(prompt, model="granite-code"):
    """A centralized function to communicate with the Ollama API."""
    try:
        payload = {
            "model": model,
            "prompt": prompt,
            "stream": False
        }
        response = requests.post(OLLAMA_URL, json=payload)
        response.raise_for_status()
        data = response.json()
        return data.get('response', 'Sorry, I could not generate a response.')
    except requests.exceptions.RequestException as e:
        error_message = f"Could not connect to Ollama server: {e}"
        print(error_message)
        return f"Error: {error_message}"
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return "Error: An internal server error occurred."

# --- Authentication Routes (largely unchanged) ---

@app.route('/')
def index():
    if 'username' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username in users and users[username]['password'] == password:
            session['username'] = username
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password.', 'error')
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username in users:
            flash('Username already exists.', 'error')
        else:
            # Create a new user with a progress dictionary
            users[username] = {
                "password": password,
                "progress": {
                    "words_learned": 0,
                    "lessons_completed": 0,
                    "chat_sessions": 0
                }
            }
            flash('Registration successful! Please log in.', 'success')
            return redirect(url_for('login'))
    return render_template('register.html')

@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('login'))

# --- Main Application Routes (Dashboard and Features) ---

def is_logged_in():
    """Helper to check if a user is logged in."""
    return 'username' in session

@app.route('/dashboard')
def dashboard():
    if not is_logged_in(): return redirect(url_for('login'))
    return render_template('dashboard.html', username=session['username'])

# --- CHAT TUTOR ---
@app.route('/chat', methods=['POST'])
def chat():
    if not is_logged_in(): return jsonify({"error": "Unauthorized"}), 401
    
    user_message = request.json.get('message')
    if not user_message: return jsonify({"error": "Message is empty"}), 400
    
    # Simulate progress update
    users[session['username']]['progress']['chat_sessions'] += 1
    
    prompt = f"You are a friendly language tutor. The user, '{session['username']}', said: '{user_message}'. Respond helpfully to continue the conversation."
    ai_message = get_ai_response(prompt)
    return jsonify({'response': ai_message})

# --- GRAMMAR CHECKER ---
@app.route('/grammar')
def grammar_page():
    if not is_logged_in(): return redirect(url_for('login'))
    return render_template('grammar.html', username=session['username'])

@app.route('/check_grammar', methods=['POST'])
def check_grammar():
    if not is_logged_in(): return jsonify({"error": "Unauthorized"}), 401
    
    text_to_check = request.json.get('text')
    if not text_to_check: return jsonify({"error": "Text is empty"}), 400
    
    # Simulate progress update
    users[session['username']]['progress']['words_learned'] += random.randint(1, 5)

    prompt = f"You are a grammar correction tool. Correct the following text and provide a brief, clear explanation of the errors. Format the output with 'Corrected Text:' and then 'Explanation:'.\n\nText: \"{text_to_check}\""
    correction = get_ai_response(prompt)
    return jsonify({'correction': correction})

# --- TRANSLATOR ---
@app.route('/translator')
def translator_page():
    if not is_logged_in(): return redirect(url_for('login'))
    return render_template('translator.html', username=session['username'])

@app.route('/translate', methods=['POST'])
def translate_text():
    if not is_logged_in(): return jsonify({"error": "Unauthorized"}), 401
    
    data = request.json
    text = data.get('text')
    target_lang = data.get('target_lang', 'Spanish') # Default to Spanish
    
    if not text: return jsonify({"error": "Text is empty"}), 400

    prompt = f"You are a translation engine. Translate the following text to {target_lang}. Provide only the translated text, with no extra commentary or labels.\n\nText: \"{text}\""
    translation = get_ai_response(prompt)
    return jsonify({'translation': translation})

# --- IDIOMS & CULTURE ---
@app.route('/idioms')
def idioms_page():
    if not is_logged_in(): return redirect(url_for('login'))
    return render_template('idioms.html', username=session['username'])

@app.route('/explain_idiom', methods=['POST'])
def explain_idiom():
    if not is_logged_in(): return jsonify({"error": "Unauthorized"}), 401
    
    phrase = request.json.get('phrase')
    if not phrase: return jsonify({"error": "Phrase is empty"}), 400
    
    # Simulate progress update
    users[session['username']]['progress']['lessons_completed'] += 1

    prompt = f"You are a cultural and linguistic expert. Explain the meaning, origin, and provide an example sentence for the following idiom or cultural phrase.\n\nPhrase: \"{phrase}\""
    explanation = get_ai_response(prompt)
    return jsonify({'explanation': explanation})

# --- PRONUNCIATION (Placeholder) ---
@app.route('/pronunciation')
def pronunciation_page():
    if not is_logged_in(): return redirect(url_for('login'))
    return render_template('pronunciation.html', username=session['username'])

# --- MY PROGRESS ---
@app.route('/progress')
def progress_page():
    if not is_logged_in(): return redirect(url_for('login'))
    user_progress = users[session['username']]['progress']
    return render_template('progress.html', username=session['username'], progress=user_progress)


if __name__ == '__main__':
    app.run(debug=True)