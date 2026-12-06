from django.shortcuts import render, redirect
from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout

from .models import Article, Comment


def index(request):
    articles = Article.objects.order_by("-date")[:3]
    return render(request, "news/index.html", {"articles": articles})


class CommentForm(forms.Form):
    author = forms.CharField(label="Ваше имя", max_length=100)
    text = forms.CharField(label="Комментарий", widget=forms.Textarea(attrs={"rows": 3}))

def article_detail(request, article_id):
    article = Article.objects.get(id=article_id)
    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            Comment.objects.create(
                article=article,
                author=form.cleaned_data["author"],
                text=form.cleaned_data["text"],
            )
            return redirect("article_detail", article_id=article_id)
    else:
        form = CommentForm()
    comments = article.comments.order_by("created_at")
    return render(request, "news/article_detail.html", {
        "article": article,
        "comments": comments,
        "form": form,
    })


def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("index")
    else:
        form = UserCreationForm()
    return render(request, "news/register.html", {"form": form})


def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            return redirect("index")
    else:
        form = AuthenticationForm()
    return render(request, "news/login.html", {"form": form})


def logout_view(request):
    logout(request)
    return redirect("index")
