# Polyglotai

Polyglotai is an AI-powered language learning platform designed to help users improve their language skills through interactive features like real-time tutoring, grammar checking, translation, and cultural idiom explanations.

## Features

- **Chat Tutor**: Practice conversation with a friendly AI tutor.
- **Grammar Checker**: Get corrections and clear explanations for your text.
- **Translator**: Translate text between multiple languages.
- **Idioms & Culture**: Learn the meaning and origin of interesting cultural phrases.
- **Progress Tracking**: Keep track of your learning journey.

## Technologies Used

- **Backend**: Flask (Python)
- **Frontend**: HTML5, Vanilla CSS, JavaScript
- **AI Integration**: Ollama (using Granite-Code or similar models)
- **Environment Management**: Python-dotenv

## Getting Started

### Prerequisites

- Python 3.x
- Ollama installed and running locally

### Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd Polyglotai
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Set up environment variables:
   Create a `.env` file in the root directory and add:
   ```env
   OLLAMA_URL=http://localhost:11434/api/generate
   ```

5. Run the application:
   ```bash
   python app.py
   ```

6. Open your browser and navigate to `http://127.0.0.1:5000`.

## Author

- [Your Name/GitHub Username]
