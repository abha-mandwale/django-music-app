from django.shortcuts import render
from .models import Genre

# Create your views here.
def genre(request):
    response = {}
    genreList = Genre.objects.all()
    response['genres'] = genreList
    print(genreList)
    if request.method == 'POST':
        print(request.POST)
        genre = Genre()
        genre.name = request.POST.get('genre_name')
        genre.description = request.POST.get('description')
        message = genre.save(genre)
        response['message'] = message
    return render(request, 'add_genre.html',response)
