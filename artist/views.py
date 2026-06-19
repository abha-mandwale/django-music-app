from django.shortcuts import render
from .models import Artist
from genre.models import Genre
from album.models import Album
from songs.models import Songs  


# Create your views here.

def artist(request):
    response = {}
    
    if request.method == 'POST':
        artist = Artist()
        artist.artist_name = request.POST.get('artist_name')
        artist.bio = request.POST.get('bio')

        genre_ids = request.POST.getlist('genre_ids')
        

        message = artist.save(artist)
        artist.genres.set(genre_ids)
        response['message'] = message
    artists = Artist.objects.prefetch_related('genres').all()
    genres = Genre.objects.all()
    response['artists'] = artists
    response['genres'] = genres
    return render(request, 'add_artist.html', response)

def edit_artist(request,artist_id):
    response = {}
    artist = Artist.objects.get(artist_id=artist_id)
    if request.method == 'POST':
        artist.artist_name = request.POST.get('artist_name')
        artist.bio = request.POST.get('bio')

        genre_ids = request.POST.getlist('genre_ids')
        
        message = artist.save(artist)
        artist.genres.set(genre_ids)
        response['message'] = message
    genres = Genre.objects.all()
    response['artists'] = Artist.objects.prefetch_related('genres').all()
    response['artist'] = artist
    response['genres'] = genres
    return render(request, 'add_artist.html', response)

def delete_artist(request,artist_id):
    response = {}
    artist_row = Artist.objects.get(artist_id=artist_id)
    message = artist_row.delete()
    response['message'] = "Artist deleted successfully" if message else "Failed to delete artist"
    artists = Artist.objects.prefetch_related('genres').all()
    genres = Genre.objects.all()
    response['artists'] = artists
    response['genres'] = genres
    return render(request, 'add_artist.html', response)

def dashboard(request):
    response = {
        "total_artists": Artist.objects.count(),
        "total_genres": Genre.objects.count(),
        "total_albums": Album.objects.count(),
        "total_songs": Songs.objects.count(),
    }
    
    return render(request, 'dashboard.html', response)

