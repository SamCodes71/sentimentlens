# 🔍 SentimentLens

A small **Django + NLP** web app that analyzes any text and returns:

- **Sentiment** (Positive / Negative / Neutral) with a compound score, using [VADER](https://github.com/cjhutto/vaderSentiment)
- **Top keywords** (stopword-filtered frequency counts)
- **Extractive summary** (frequency-based sentence scoring)
- A saved **history** of analyses (Django ORM + admin)
- A **JSON API** endpoint

## Quick start

```bash
git clone https://github.com/<your-username>/sentimentlens.git
cd sentimentlens
python -m venv venv && source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000

## API

```bash
curl -X POST http://127.0.0.1:8000/api/analyze/ \
  -H "Content-Type: application/json" \
  -d '{"text": "I love this product. Shipping was fast and support was great!"}'
```

Response:

```json
{
  "sentiment": {"label": "Positive", "compound": 0.9, "positive": 40.0, "neutral": 60.0, "negative": 0.0},
  "keywords": [["love", 1], ["product", 1]],
  "summary": "...",
  "word_count": 12,
  "sentence_count": 2
}
```

## Project layout

```
config/            Django project settings & root URLs
analyzer/
  nlp.py           NLP logic (sentiment, keywords, summary)
  views.py         Web UI + JSON API
  models.py        Analysis history
  templates/       HTML UI
  tests.py         Unit & view tests
```

## Tests

```bash
python manage.py test
```

## Ideas for extension

Swap VADER for a Hugging Face transformer, add named-entity recognition with spaCy, or add language detection.

## License

MIT

## Deploying on Render

1. Push this repo to GitHub.
2. On [render.com](https://render.com): **New → Web Service** → connect the repo.
3. Settings:
   - **Build Command:** `./build.sh`
   - **Start Command:** `gunicorn config.wsgi:application`
4. Environment variables:
   - `DJANGO_SECRET_KEY` = any long random string
   - `DJANGO_DEBUG` = `0`
   - `PYTHON_VERSION` = `3.12.3`

Note: on the free plan the SQLite database resets on each redeploy, so analysis history is not permanent.
