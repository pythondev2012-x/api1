from django.db import models

class Article(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField()
    age = models.IntegerField(null=True, blank=True)

    def __str__(self):
        return self.title


