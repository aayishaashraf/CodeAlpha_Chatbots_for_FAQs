# 🤖 Intelligent FAQ Chatbot

An NLP-driven chatbot designed to resolve user queries by calculating semantic similarity against a Knowledge Base. Unlike keyword-matching bots, this tool understands the "context" of a question.

## ✨ Features
- **Semantic Matching:** Uses **TF-IDF Vectorization** and **Cosine Similarity** to find the closest answer regardless of exact phrasing.
- **Confidence Thresholding:** Implements a logic gate (0.2 score) to handle out-of-scope queries gracefully.
- **Interactive GUI:** A custom chat interface built with `Tkinter` and `ScrolledText` for a professional user experience.
- **NLP Preprocessing:** Lowercase normalization and tokenization for robust text comparison.

## 🚀 Getting Started
1. **Requirements:** `pip install scikit-learn nltk`
2. **Execution:** `python faq_gui_bot.py`
3. **Test Queries:** Try "Pass reset" or "Tell me about security" to see the similarity engine in action.

## 🛠️ Tech Stack
- **Library:** Scikit-Learn
- **Algorithm:** TF-IDF & Cosine Similarity
- **Frontend:** Tkinter