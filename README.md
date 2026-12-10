# TSP AI 1.0

## Project Overview

TSP AI is a web-based machine learning chatbot developed
as a Python Pro final project.

The application uses Natural Language Processing and
K-Nearest Neighbors (KNN) to classify user questions
and provide appropriate responses.

## Features

- Interactive AI chatbot
- Machine learning classification
- Natural Language Processing using TF-IDF
- SQLite conversation storage
- Automatic conversation history retrieval
- Conversation deletion
- Modern dark-mode interface
- Suggested questions
- Unknown question handling

## Technologies Used

- Python
- Flask
- Pandas
- Scikit-learn
- SQLite
- HTML
- CSS
- JavaScript
- JSON

## Installation

Create a virtual environment:

```bash
python3 -m venv venv
```

Activate the virtual environment on macOS:

```bash
source venv/bin/activate
```

Install the required libraries:

```bash
pip install -r requirements.txt
```

## Running the Application

```bash
python app.py
```

Open your browser and visit:

http://127.0.0.1:5000

## How It Works

1. The chatbot loads training data from intents.json.
2. Pandas organises the training dataset.
3. TF-IDF converts text into numerical features.
4. KNN predicts the user's intention.
5. The chatbot selects an appropriate response.
6. SQLite stores the conversation history.
7. Flask connects the backend to the web interface.

## Limitations

TSP AI is an intent-based chatbot rather than a
generative AI model. Its knowledge is limited to
its training dataset.

## Future Improvements

- Larger training dataset
- Voice recognition
- Multiple conversation sessions
- User authentication
- Large language model integration


##Developer


Tea Sovanpanha


Python Pro Final Project

2026