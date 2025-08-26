from django.urls import path
from .views import NotebookListApiView, NotebookDeleteApiView, NotebookDetailApiView, NotebookUpdateApiView


urlpatterns = [
        path('notebook/', NotebookListApiView.as_view()),
        path('notebook/delete/<int:pk>/', NotebookDeleteApiView.as_view()),
        path('notebook/create/', NotebookDeleteApiView.as_view()),
        path('notebook/detail/<int:pk>/', NotebookDetailApiView.as_view()),
        path('notebook/update/<int:pk>/', NotebookUpdateApiView.as_view()),
        ]