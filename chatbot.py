
import json
from pathlib import Path

import nltk
from nltk.corpus import stopwords
from nltk.tokenize import wordpunct_tokenize
from nltk.stem import PorterStemmer

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# ==================================
# 1. NLP PREPROCESSING
# ==================================

stop_words = set(stopwords.words("english"))

# Keep negative words because they can change meaning
stop_words = stop_words - {"no", "not", "nor"}

stemmer = PorterStemmer()


def preprocess_text(text):

    # Convert to lowercase
    text = text.lower()

    # Split sentence into words
    words = wordpunct_tokenize(text)

    # Remove punctuation and numbers
    words = [word for word in words if word.isalpha()]

    # Remove stopwords
    words = [word for word in words if word not in stop_words]

    
    # Apply stemming
    words = [stemmer.stem(word) for word in words]

    # Normalize common synonyms
    synonyms = {
        "time": "hour",
        "open": "hour"
    }

    words = [
        synonyms.get(word, word)
        for word in words
    ]

    return words



# ==================================
# 2. LOAD FAQ DATABASE
# ==================================

project_folder = Path(__file__).resolve().parent
faq_file = project_folder / "faq.json"

with open(faq_file, "r", encoding="utf-8") as file:
    faqs = json.load(file)


# ==================================
# 3. TF-IDF VECTORIZATION
# ==================================

vectorizer = TfidfVectorizer(
    analyzer=preprocess_text
)

# Convert all FAQ questions into numerical vectors
faq_questions = [faq["question"] for faq in faqs]

faq_vectors = vectorizer.fit_transform(faq_questions)


# ==================================
# 4. QUESTION MATCHING
# ==================================

def find_best_match(user_question):

    # Convert user question into a vector
    user_vector = vectorizer.transform([user_question])

    # Compare user question with all FAQ questions
    similarity_scores = cosine_similarity(
        user_vector,
        faq_vectors
    ).flatten()

    # Find the highest similarity score
    best_index = similarity_scores.argmax()

    best_score = similarity_scores[best_index]

    # Reject weak matches
    if best_score < 0.20:
        return None, best_score

    # Return the matching FAQ and score
    return faqs[best_index], best_score


# ==================================
# 5. TEST THE CHATBOT
# ==================================

if __name__ == "__main__":

    print("COLLEGE FAQ CHATBOT")
    print("-------------------")

    while True:

        user_question = input("\nAsk your question (type exit to quit): ")

        if user_question.lower().strip() == "exit":
            print("Goodbye!")
            break

        if not user_question.strip():
            print("Please enter a question.")
            continue

        matched_faq, score = find_best_match(user_question)

        if matched_faq:

            print("\nChatbot:", matched_faq["answer"])
            print("Similarity score:", round(float(score), 3))

        else:

            print("\nChatbot: Sorry, I couldn't find a relevant answer.")
            print("Similarity score:", round(float(score), 3))
