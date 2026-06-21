from django import forms
from .models import Post


class PostForm(forms.Form):
    title = forms.CharField(max_length=100)
    content = forms.CharField(widget=forms.Textarea)


class PostModelForm(forms.ModelForm):

    class Meta:
        model = Post
        fields = ['title', 'content']


class RegisterForm(forms.Form):
    username = forms.CharField(max_length=50)

    email = forms.EmailField()

    password = forms.CharField(
        widget=forms.PasswordInput
    )


class BookForm(forms.Form):

    title = forms.CharField()

    author = forms.CharField()

    price = forms.IntegerField()

from .models import Student


class StudentForm(forms.ModelForm):

    class Meta:

        model = Student

        fields = [
            'first_name',
            'last_name',
            'age'
        ]