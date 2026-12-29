
# CodeAlpha FAQ Chatbot

An NLP-based Frequently Asked Questions (FAQ) chatbot developed using Python, NLTK, Scikit-learn and Streamlit.

## Project Overview

This project allows users to ask questions about college services and receive relevant answers from a predefined FAQ knowledge base.

It uses Natural Language Processing and text similarity techniques to identify the most relevant FAQ.

## Features

- Interactive chatbot interface
- FAQ knowledge base using JSON
- Text preprocessing using NLTK
- Stopword removal and stemming
- TF-IDF vectorization
- Cosine similarity matching
- Synonym normalization
- Similarity threshold for unmatched questions
- Chat history and clear chat option

## Technologies Used

- Python
- NLTK
- Scikit-learn
- Streamlit
- JSON

## Project Structure

```text
CodeAlpha_FAQChatbot/
├── app.py
├── chatbot.py
├── faq.json
├── test_faq.py
├── requirements.txt
├── README.md
├── .gitignore
└── screenshots/
```

## Installation

1. Clone this repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Navigate into the project:

```bash
cd CodeAlpha_FAQChatbot
```

3. Create a virtual environment:

```bash
python -m venv .venv
```

4. Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Download NLTK stopwords:

```bash
python -c "import nltk; nltk.download('stopwords')"
```

## Run the Application

```bash
streamlit run app.py
```

## How It Works

1. The user enters a question.
2. NLTK preprocesses the text.
3. TF-IDF converts questions into numerical vectors.
4. Cosine similarity compares the user's question against stored FAQs.
5. The chatbot returns the best matching answer.
6. Unrelated questions receive a fallback response.

## Limitations

- Uses a predefined FAQ dataset.
- Uses word-based similarity rather than a generative language model.
- Synonym handling is based on manually defined rules.
- Answers are limited to the available FAQ knowledge base.

## Screenshots

See the screenshots folder for the application interface.

## Internship

Developed as part of the CodeAlpha Artificial Intelligence Internship.

## Author

Anand B
