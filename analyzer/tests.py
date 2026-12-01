import json

from django.test import TestCase
from django.urls import reverse

from . import nlp


class NLPTests(TestCase):
    def test_positive(self):
        self.assertEqual(nlp.sentiment("I love this, it's wonderful!")["label"], "Positive")

    def test_negative(self):
        self.assertEqual(nlp.sentiment("This is terrible and I hate it.")["label"], "Negative")

    def test_keywords_skip_stopwords(self):
        words = [w for w, _ in nlp.keywords("Django makes web development with Django fast")]
        self.assertEqual(words[0], "django")
        self.assertNotIn("with", words)

    def test_summary_length(self):
        text = "Cats are great. Cats sleep a lot. Dogs bark loudly. Cats purr when happy."
        self.assertLessEqual(len(nlp.summarize(text, 2).split(". ")), 2)


class ViewTests(TestCase):
    def test_home_get(self):
        self.assertEqual(self.client.get(reverse("home")).status_code, 200)

    def test_home_post_saves(self):
        r = self.client.post(reverse("home"), {"text": "What a fantastic day, I feel great!"})
        self.assertContains(r, "Positive")

    def test_api(self):
        r = self.client.post(reverse("api_analyze"), json.dumps({"text": "Awful service."}),
                             content_type="application/json")
        self.assertEqual(r.json()["sentiment"]["label"], "Negative")

    def test_api_validation(self):
        r = self.client.post(reverse("api_analyze"), json.dumps({"text": ""}),
                             content_type="application/json")
        self.assertEqual(r.status_code, 400)
