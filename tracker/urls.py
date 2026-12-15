from django.urls import path
from . import views
urlpatterns = [
    path("dashboard/", views.dashboard, name="dashboard"),
    path("foods/", views.food_list, name="food_list"),
    path("foods/add/", views.food_create, name="food_create"),
    path("foods/<int:pk>/edit/", views.food_edit, name="food_edit"),
    path("foods/<int:pk>/delete/", views.food_delete, name="food_delete"),
    path("meals/add/", views.log_create, name="log_create"),
    path("meals/<int:pk>/edit/", views.log_edit, name="log_edit"),
    path("meals/<int:pk>/delete/", views.log_delete, name="log_delete"),
]
