from django import forms
from django.forms import DateTimeInput
from django.contrib.auth import get_user_model

from .models import Comment, Post


User = get_user_model()


class EditProfileForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email']


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['text',]


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'text', 'pub_date', 'image', 'location', 'category']
        widgets = {
            'pub_date': DateTimeInput(attrs={'type': 'datetime-local'})
        }
