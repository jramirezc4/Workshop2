import matplotlib.pyplot as plt
import matplotlib
import io
import urllib, base64
from urllib import request

from django.shortcuts import render
from django.http import HttpResponse

from .models import Movie



# Create your views here.

def home(request):
    # código HTML en views :(
    # return HttpResponse('<h1>Welcome to Home Page</h1>')
    
    #uso de plantilla sin parámetros
    #return render(request, 'home.html')

    # uso de plantilla con parámetros
    #return render(request, 'home.html', {'name':'Paola Vallejo'})

    # búsqueda de películas
    searchTerm = request.GET.get('searchMovie')

    # si se está buscando una película
    if searchTerm:
        # lista únicamente la(s) película(s) cuyo título contiene el nombre buscado
        movies = Movie.objects.filter(title__icontains=searchTerm)
    else: 
        # lista todas las películas de la base de datos
        movies = Movie.objects.all()
    return render(request, 'home.html', {'searchTerm':searchTerm, 'movies': movies})



 # Función para 'About'
def about(request):
    #return HttpResponse('<h1>Welcome to About Page</h1>')
   
    #uso de plantilla sin parámetros
    return render(request, 'about.html')

def statistics_view(request):
    matplotlib.use('Agg')
    # Obtener todas las películas (omitimos géneros vacíos)
    all_movies = Movie.objects.exclude(genre__exact='')
    # Crear un diccionario para almacenar la cantidad de películas por género
    movie_counts_by_genre = {}
    # Filtrar las películas por género y contar la cantidad de películas por género
    for movie in all_movies:
        genre = movie.genre  # ya no puede ser vacío
        if genre in movie_counts_by_genre:
            movie_counts_by_genre[genre] += 1
        else:
            movie_counts_by_genre[genre] = 1
    # Ancho de las barras
    bar_width = 0.5
    # Posiciones de las barras
    bar_positions = range(len(movie_counts_by_genre))
    # Crear la gráfica de barras
    plt.figure(figsize=(8,4))
    plt.bar(bar_positions, list(movie_counts_by_genre.values()), width=bar_width, align='center')
    # Personalizar la gráfica
    plt.title('Movies per genre')
    plt.xlabel('Genre')
    plt.ylabel('Number of movies')
    plt.xticks(bar_positions, list(movie_counts_by_genre.keys()), rotation=90)
    # Ajustar el espaciado entre las barras
    plt.subplots_adjust(bottom=0.3)
    # Guardar la gráfica en un objeto BytesIO
    buffer = io.BytesIO()
    plt.savefig(buffer, format='png')
    buffer.seek(0)
    plt.close()
    # Convertir la gráfica a base64
    image_png = buffer.getvalue()
    buffer.close()
    graphic_genre = base64.b64encode(image_png).decode('utf-8')

    # --- Gráfica por años ---
    # Obtener películas con año definido
    all_movies_for_year = Movie.objects.exclude(year__isnull=True)
    movie_counts_by_year = {}
    for movie in all_movies_for_year:
        yr = movie.year
        if yr in movie_counts_by_year:
            movie_counts_by_year[yr] += 1
        else:
            movie_counts_by_year[yr] = 1

    # Ordenar los años
    sorted_years = sorted(movie_counts_by_year.keys())
    year_positions = range(len(sorted_years))

    plt.figure(figsize=(10,4))
    plt.bar(year_positions, [movie_counts_by_year[y] for y in sorted_years], width=bar_width, align='center')
    plt.title('Movies per year')
    plt.xlabel('Year')
    plt.ylabel('Number of movies')
    plt.xticks(year_positions, [str(y) for y in sorted_years], rotation=90)
    plt.subplots_adjust(bottom=0.3)

    buffer2 = io.BytesIO()
    plt.savefig(buffer2, format='png')
    buffer2.seek(0)
    plt.close()
    image_png2 = buffer2.getvalue()
    buffer2.close()
    graphic_year = base64.b64encode(image_png2).decode('utf-8')

    # Renderizar la plantilla statistics.html con ambas gráficas
    return render(request, 'statistics.html', {'graphic': graphic_genre, 'graphic_by_year': graphic_year})

def signup(request):
    email = request.GET.get('email')
    return render(request, 'signup.html', {'email': email})