from django import forms


class TextForm(forms.Form):
    text = forms.CharField(
        label="Your text",
        min_length=5,
        max_length=5000,
        widget=forms.Textarea(attrs={"rows": 7, "placeholder": "Paste a review, tweet, article..."}),
    )
