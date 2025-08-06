from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('primary/', views.PrimaryIndexView.as_view(), name='primary-index'),
    path('primary/<int:pk>/', views.PrimaryDetailView.as_view(), name='primary-detail'),
    path('primary/create/', views.PrimaryCreateView.as_view(), name='primary-create'),
    path('primary/<int:pk>/update/', views.PrimaryUpdateView.as_view(), name='primary-update'),
    path('primary/<int:pk>/delete/', views.PrimaryDeleteView.as_view(), name='primary-delete'),

    path('secondary/', views.SecondaryIndexView.as_view(), name='secondary-index'),
    path('secondary/<int:pk>/', views.SecondaryDetailView.as_view(), name='secondary-detail'),
    path('secondary/create/', views.SecondaryCreateView.as_view(), name='secondary-create'),
    path('secondary/<int:pk>/update/', views.SecondaryUpdateView.as_view(), name='secondary-update'),
    path('secondary/<int:pk>/delete/', views.SecondaryDeleteView.as_view(), name='secondary-delete'),

    path('tertiary/', views.TertiaryIndexView.as_view(), name='tertiary-index'),
    path('tertiary/<int:pk>/', views.TertiaryDetailView.as_view(), name='tertiary-detail'),
    path('tertiary/create/', views.TertiaryCreateView.as_view(), name='tertiary-create'),
    path('tertiary/<int:pk>/update/', views.TertiaryUpdateView.as_view(), name='tertiary-update'),
    path('tertiary/<int:pk>/delete/', views.TertiaryDeleteView.as_view(), name='tertiary-delete'),
]
