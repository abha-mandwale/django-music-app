from django.shortcuts import render

# Create your views here.
from .models import Album
from artist.models import Artist

def album(request):
    response = {}
    if request.method == 'POST':
        print(request.POST)
        artist_id = request.POST.get('artist_id')
        artist = Artist.objects.get(
            artist_id=artist_id
        )
        album = Album()
        album.album_name = request.POST.get('album_name')
        album.release_date = request.POST.get('release_date')
        album.cover_image = request.FILES.get('cover_image')
        album.artist = artist
        message = album.save(album)
        response['message'] = message
    response['artists'] = Artist.objects.all()
    response['albums'] = Album.objects.all()
    return render(request, 'add_album.html', response)  


