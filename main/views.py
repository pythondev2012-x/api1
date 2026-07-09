from django.shortcuts import render
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from . import seriallize
from . import models

@api_view(['GET'])
def article_list(request):
    articles = models.Article.objects.all()
    article_sr = seriallize.ArticleSerializer(articles, many=True)

    data = {
        "article": article_sr.data
    }

    return Response(data)

@api_view(['POST'])
def article_create(request):
    articleSr = seriallize.ArticleSerializer(data=request.data)
    if articleSr.is_valid():
        articleSr.save()
        data = {
            "message": "Article created successfully",
            "article": articleSr.data,
        }
        return Response(data)
    return Response({"message":"xatolik"})