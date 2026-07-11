from rest_framework import status
from rest_framework.response import Response
from . import seriallize
from . import models
from rest_framework.views import APIView

class Article(APIView):
    def get(self, request):
        articles = models.Article.objects.all()
        article_sr = seriallize.ArticleSerializer(articles, many=True)
        data = {
            "message": "success",
            "article": article_sr.data,
        }
        return Response(data, status=status.HTTP_200_OK)
    def post(self, request):
        articlesr = seriallize.ArticleSerializer(data=request.data)
        if articlesr.is_valid():
            articlesr.save()
            data = {
                "message": "success",
                "article": articlesr.data,
            }
            return Response(data, status=status.HTTP_201_CREATED)
        return Response({"message":"xatolik"}, status=status.HTTP_400_BAD_REQUEST)



class Articledetail(APIView):
    def get(self, request, pk):
        article = models.Article.objects.get(pk=pk)
        article_sr = seriallize.ArticleSerializer(article)

        data = {
            "message": "success",
            "article": article_sr.data,
        }
        return Response(data, status=status.HTTP_200_OK)

    def put(self, request, pk):
        article = models.Article.objects.get(pk=pk)
        article_sr = seriallize.ArticleSerializer(article, data=request.data)

        if article_sr.is_valid():
            article_sr.save()
            data = {
                "message": "success",
                "article": article_sr.data,
            }
            return Response(data, status=status.HTTP_200_OK)
        return Response({"message":"xatolik"}, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, pk):
        article = models.Article.objects.get(pk=pk)
        article_sr = seriallize.ArticleSerializer(article, data=request.data, partial=True)

        if article_sr.is_valid():
            article_sr.save()
            data = {
                "message": "success",
                "article": article_sr.data,
            }
            return Response(data, status=status.HTTP_200_OK)
        return Response({"message":"xatolik"}, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        article = models.Article.objects.get(pk=pk)
        article.delete()
        return Response({"message":"success"}, status=status.HTTP_200_OK)












































































































#
# @api_view(['GET'])
# def article_list(request):
#     articles = models.Article.objects.all()
#     article_sr = seriallize.ArticleSerializer(articles, many=True)
#
#     data = {
#         "article": article_sr.data
#     }
#
#     return Response(data)
#
# @api_view(['POST'])
# def article_create(request):
#     articleSr = seriallize.ArticleSerializer(data=request.data)
#     if articleSr.is_valid():
#         articleSr.save()
#         data = {
#             "message": "Article created successfully",
#             "article": articleSr.data,
#         }
#         return Response(data)
#     return Response({"message":"xatolik"})