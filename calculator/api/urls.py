from django.urls import path
from .views import AddView, SubtractView, MultiplyView, DivideView

urlpatterns = [
    path("add/", AddView.as_view()),
    path("subtract/", SubtractView.as_view()),
    path("multiply/", MultiplyView.as_view()),
    path("divide/", DivideView.as_view()),
]
