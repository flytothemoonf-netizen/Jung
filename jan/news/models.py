from django.db import models


class Article(models.Model):
    CATEGORIES = [
        ("Птицы", "Птицы"),
        ("Город", "Город"),
        ("Погода", "Пogода"),
        ("Спорт", "Спорт"),
    ]

    category = models.CharField("Рубрика", max_length=50, choices=CATEGORIES)
    title = models.CharField("Заголовок", max_length=200)
    text = models.TextField("Текст новости")
    author = models.CharField(max_length=100, blank=True)
    image = models.ImageField(upload_to="news_images/", blank=True, null=True)
    date = models.DateField("Дата публикации")

    def __str__(self):
        return self.title
class Comment(models.Model):
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name="comments")
    author = models.CharField(max_length=100)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Комментарий от {self.author} к «{self.article.title}»"
