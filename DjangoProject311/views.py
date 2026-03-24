from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from cinema.models import Movie, Session, Ticket

def index(request):
    """Главная страница"""
    movies = Movie.objects.all()
    context = {
        'movies': movies,
    }
    return render(request, 'index.html', context)


@require_http_methods(["GET"])
def get_movies_data(request):
    """API: Получить все фильмы для фронтенда"""
    movies = Movie.objects.filter(is_active=True)
    data = []
    for movie in movies:
        data.append({
            'id': movie.id,
            'title': movie.title,
            'year': movie.release_date.year if movie.release_date else 2024,
            'rating': float(movie.imdb_rating),
            'poster': movie.poster,
            'genre': movie.genre.lower(),
            'isNew': movie.is_new,
            'isPopular': movie.is_popular,
        })
    return JsonResponse(data, safe=False)


@require_http_methods(["GET"])
def get_movie_detail(request, movie_id):
    """API: Детали фильма"""
    try:
        movie = Movie.objects.get(id=movie_id, is_active=True)
        data = {
            'id': movie.id,
            'title': movie.title,
            'poster': movie.poster,
            'description': movie.description,
            'age_rating': movie.age_rating,
            'duration': movie.duration,
            'genre': movie.genre,
            'imdb': float(movie.imdb_rating),
            'director': movie.director,
        }
        return JsonResponse(data)
    except Movie.DoesNotExist:
        return JsonResponse({'error': 'Фильм не найден'}, status=404)

def ticket_cinema(request):
    tickets = Ticket.objects.all()
    context = {
        'tickets': tickets,
    }
    return render(request, 'ticket_cinema.html', context)