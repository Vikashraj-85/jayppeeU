from django import forms

class userform(forms.Form):
    name=forms.CharField()
    password=forms.CharField()