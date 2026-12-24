from django.urls import path
from game.views import home, question, answer
urlpatterns = [path("", home), path("api/question/", question), path("api/answer/", answer)]
