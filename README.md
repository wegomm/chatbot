# DeepSeek Chatbot Application

This is a local chatbot demo application built with FastAPI and the DeepSeek LLM model. The application provides a web interface where users can interact with the chatbot through their browser.

## Project Structure

```
chatbot/
├── app/
│   ├── __init__.py
│   ├── main.py
│   └── chat_model.py
├── static/
├── templates/
│   └── index.html
├── .env
└── requirements.txt
```

## Prerequisites

- Python 3.8 or higher
- DeepSeek API key

## Setup Instructions

1. Create a virtual environment:
   ```bash
   python -m venv venv
   ```

2. Activate the virtual environment:
   - Windows:
     ```bash
     .\venv\Scripts\activate
     ```
   - Linux/Mac:
     ```bash
     source venv/bin/activate
     ```

3. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

4. Configure your environment:
   - Copy the contents of `.env` file
   - Replace `your_api_key_here` with your actual DeepSeek API key

## Running the Application

1. Make sure your virtual environment is activated

2. Start the application with hot reload enabled:
   ```bash
   uvicorn app.main:app --host 0.0.0.0 --port 8080 --reload
   ```

3. Open your web browser and navigate to:
   ```
   http://localhost:8080
   ```

## Features

- Clean and responsive web interface
- Real-time chat interaction
- Message history display
- Powered by DeepSeek LLM model
- FastAPI backend for efficient processing

## Usage

1. The chat interface will open in your browser
2. Type your message in the input box at the bottom
3. Press "Send" or hit Enter to submit your message
4. The chatbot will process your message and display its response above

## Notes

- The chat history is currently stored in memory and will be cleared when the server restarts
- Make sure to keep your DeepSeek API key secure and never commit it to version control
- The application runs on port 8080 by default
