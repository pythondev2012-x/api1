from rest_framework import serializers
from . import models

class ArticleSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Article
        fields = ['id', 'title', 'content', 'age']

    def validate_age(self, value):
        if value < 18:
            raise serializers.ValidationError("Yosh 18 dan katta bo'lishi kerak")
        return value

    def validate_title(self, value):
        if "salom" not in value:
            raise serializers.ValidationError("Salom bo'lishi shart")
        return value
