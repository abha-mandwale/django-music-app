from django.urls import path
from . import views 

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('artist/', views.artist, name='artist'),
    path('artist/edit/<int:artist_id>/', views.edit_artist, name='edit_artist'),
    path('artist/delete/<int:artist_id>/', views.delete_artist, name='delete_artist'),
]