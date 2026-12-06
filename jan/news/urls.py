from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("news/<int:article_id>/", views.article_detail, name="article_detail"),
    path("register/", views.register, name="register"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
]
