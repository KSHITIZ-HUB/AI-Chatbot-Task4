# SmartBot — Task 4: Making a Chatbot

A lightweight AI-style commercial chatbot built with Python and Flask. It provides instant responses using predefined input patterns and can be embedded into a website interface.

## Features

- Instant chatbot responses
- Predefined commercial input patterns
- Product, pricing, support, hours, and internship responses
- Simple website chatbot interface
- Flask backend API
- Responsive design
- Health-check endpoint
- Lightweight and easy to deploy

## Project Structure

```text
AI-Chatbot-Task4/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env.example
├── templates/
│   └── index.html
└── static/
    └── style.css
```

## Run Locally

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Start the chatbot

```bash
python app.py
```

### 3. Open in your browser

```text
http://127.0.0.1:5000
```

## Example Queries

Try:

- Hello
- What products do you offer?
- How much does it cost?
- What are your working hours?
- How can I contact support?
- Do you provide internships?
- Thank you

## Security and Privacy

This version uses predefined patterns and does not send user messages to an external AI provider. Do not add API keys or credentials directly to the source code.

## Testing

The chatbot was designed around predefined commercial intents. Test both matching queries and unknown queries to verify that the fallback response works correctly.

## Future Improvements

- Connect an LLM or retrieval-based knowledge base
- Add database-backed conversation history
- Add authentication
- Add multilingual support
- Deploy with a production WSGI server
- Add analytics for unanswered questions

## Internship Task

**Task 4: Making a Chatbot**
