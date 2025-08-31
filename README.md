# MediAssist AI — Patient Symptom Triage Chatbot

A web-based AI chatbot that helps triage patients based on their symptoms using natural language processing.

## Features

- Natural language symptom collection
- AI-powered triage classification
- Automatic doctor handover note generation
- Simple and intuitive chat interface
- Real-time confidence scoring

## Setup

1. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the Application

1. Start the FastAPI backend:
```bash
uvicorn src.main:app --reload
```

2. In a new terminal, start the Streamlit frontend:
```bash
streamlit run src/streamlit_app.py
```

3. Open your browser and navigate to:
- Frontend: http://localhost:8501
- API docs: http://localhost:8000/docs

## Architecture

- Frontend: Streamlit chat interface
- Backend: FastAPI REST API
- AI Model: HuggingFace zero-shot classifier
- API Endpoints:
  - POST `/triage/`: Process symptoms and return triage category

## Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request
