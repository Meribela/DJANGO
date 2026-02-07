from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('create/', views.create_data),
    path('read/', views.read_data),
    path('delete/<int:id>/', views.delete_student),
    path('admin/', admin.site.urls),
]
