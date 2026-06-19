from django.shortcuts import render
from .models import Songs



# Create your views here.
from album.models import Album
from artist.models import Artist
from genre.models import Genre
def song(request):
    response = {}
    if request.method == 'POST':
        print(request.POST)
        album_id = request.POST.get('album_id')
        album = Album.objects.get(
            album_id = album_id
        )
        
        artist_id = request.POST.get('artist_id')
        if  artist_id:
            artist = Artist.objects.get(
                artist_id = artist_id
            )
        
        genre_ids = request.POST.getlist('genre_ids')
        genres = []
        for genre_id in genre_ids:
            genre = Genre.objects.get(
                genre_id = genre_id
            )
            genres.append(genre)    
        
        song = Songs()
        song.song_name = request.POST.get('song_name')
        song.duration = request.POST.get('duration')
        song.album = album
        message = song.save(song)
        song.artist.set([artist]) if artist_id else None
        song.genre.set(genres)
        
        response['message'] = message
    response['albums'] = Album.objects.all()
    response['artists'] = Artist.objects.all()
    response['songs'] = Songs.objects.select_related('album').prefetch_related('artist', 'genre').all()
    response['genres'] = Genre.objects.all()
    return render(request, 'add_song.html', response)
