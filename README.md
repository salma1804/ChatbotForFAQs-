# CodeAlpha — FAQ Chatbot (Task 2)

A chatbot that answers internship-related FAQs using NLP techniques:
**NLTK** for text preprocessing and **TF-IDF + Cosine Similarity** for question matching.

---

## Project structure

```
CodeAlpha_FaqChatbot/
├── app.py            ← Flask web server (run this)
├── nlp_engine.py     ← NLP logic: preprocessing + matching
├── faqs.py           ← FAQ knowledge base (edit to change topic)
├── requirements.txt  ← Python dependencies
├── templates/
│   └── index.html    ← Chat UI page
└── static/
    ├── style.css     ← Styles
    └── script.js     ← Frontend logic
```

---

## How to run

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the server
```bash
python app.py
```

### 3. Open your browser
```
http://localhost:5000
```

---

## How it works

1. **FAQs** — a list of questions + answers defined in `faqs.py`
2. **Preprocessing** — user input is lowercased, punctuation removed, stopwords dropped, and words stemmed using NLTK
3. **TF-IDF** — each FAQ and each user question is converted into a numerical vector using `scikit-learn`'s `TfidfVectorizer`
4. **Cosine Similarity** — the user's vector is compared against all FAQ vectors; the closest match is returned as the answer
5. **Flask** — serves the chat UI and exposes a `/chat` API endpoint

---

## Customizing the FAQs

Open `faqs.py` and edit the `FAQS` list. Each entry looks like:

```python
{
    "question": "Your question here?",
    "answer": "The answer the bot will give.",
    "tags": ["keyword1", "keyword2"]  # extra hints for matching
},
```

Add as many as you like — the more entries, the smarter the bot.