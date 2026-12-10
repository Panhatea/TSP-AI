import json
import random
import pandas as pd
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.neighbors import KNeighborsClassifier


class Chatbot:

    def __init__(self):
        self.responses = {}

        # Load training dataset
        path = Path(__file__).parent / "intents.json"

        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)

        training_data = []

        # Prepare training data
        for intent in data["intents"]:
            tag = intent["tag"]
            self.responses[tag] = intent["responses"]

            for pattern in intent["patterns"]:
                training_data.append({
                    "text": pattern,
                    "tag": tag
                })

        # Create Pandas DataFrame
        self.df = pd.DataFrame(training_data)

        # Convert text into numerical features
        self.vectorizer = TfidfVectorizer()

        X = self.vectorizer.fit_transform(self.df["text"])
        y = self.df["tag"]

        # Train KNN model
        self.model = KNeighborsClassifier(
            n_neighbors=3,
            weights="distance",
            metric="cosine"
        )

        self.model.fit(X, y)

    def get_response(self, message):

        if not message.strip():
            return "Please enter a message."

        # Process user input
        user_input = self.vectorizer.transform([message])

        # Handle unfamiliar questions
        if user_input.nnz == 0:
            return "I'm still learning. Could you ask me something else?"

        distances, _ = self.model.kneighbors(
            user_input,
            n_neighbors=1
        )

        if distances[0][0] > 0.65:
            return "I'm not sure how to answer that yet."

        # Predict the user's intention
        prediction = self.model.predict(user_input)[0]

        # Return an appropriate response
        return random.choice(self.responses[prediction])


# Test the chatbot
if __name__ == "__main__":

    bot = Chatbot()

    print("TSP AI is online!")
    print("Type 'exit' to stop.")

    while True:
        message = input("You: ")

        if message.lower().strip() == "exit":
            print("TSP AI: Goodbye!")
            break

        print("TSP AI:", bot.get_response(message))