from django.contrib import admin
from django.urls import path
from mysite import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index),
    path('second/', views.second_page),
    path('page1/', views.page1),
    path('page2/', views.page2),
    path('page3/', views.page3),
    path('page4/', views.page4),
    path('page5/', views.page5),
]

