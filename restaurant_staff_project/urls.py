from django.contrib import admin
from django.urls import path
from staff_list import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),

    # Staff list
    path('staff/', views.staff_list, name='staff_list'),

    # Staff detail using slug
    path('staff/<slug:slug>/', views.staff_detail, name='staff_detail'),




]

