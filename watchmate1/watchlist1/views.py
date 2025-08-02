from django.shortcuts import render
# from watchlist1.models import Movie
from django.http import JsonResponse
# Create your views here.
# def movie_list(request):
#     movie=Movie.objects.all()
#     output={'Movie':list(movie.values())}
#     return JsonResponse(output)

# def movie_details(request,pk):
#     mov=Movie.objects.get(pk=pk)
#     data={'movie_name':mov.name,
#           'movie_des':mov.description}
#     return JsonResponse(data)

from django.urls import reverse
from django.http import HttpResponse

def home_page_give(request):
    endpoints = [
        {'url': '/Watchlist/movies/', 'desc': '📽️ Get list of all movies'},
        {'url': '/Watchlist/movies/1/', 'desc': '🎞️ Get details of movie with ID=1'},
        {'url': '/Watchlist/1/review', 'desc': '💬 Get all reviews for movie with ID=1'},
        {'url': '/Watchlist/1/review-create', 'desc': '➕ Create a review for movie with ID=1'},
        {'url': '/Watchlist/reviews/1/', 'desc': '🔍 Get details of review with ID=1'},
        {'url': '/Watchlist/stream/', 'desc': '📡 List all stream platforms (via ViewSet)'},
        {'url': '/admin/', 'desc': '👨‍💻 Django Admin Panel'},
        {'url': '/api-auth/login/', 'desc': '🔐 Login to browsable API (DRF Auth)'},
    ]

    html = """
    <html>
    <head>
        <title>WatchList API Home</title>
        <style>
            body { font-family: Arial; padding: 20px; background: #f9f9f9; }
            h1 { color: #333; }
            table { border-collapse: collapse; width: 100%; }
            th, td { text-align: left; padding: 12px; border-bottom: 1px solid #ddd; }
            th { background-color: #f2f2f2; }
            a { color: #007bff; text-decoration: none; }
            a:hover { text-decoration: underline; }
        </style>
    </head>
    <body>
        <h1>🎬 Available API Endpoints</h1>
        <table>
            <tr>
                <th>URL</th>
                <th>Functionality</th>
            </tr>
    """

    for endpoint in endpoints:
        html += f"""
            <tr>
                <td><a href="{endpoint['url']}">{endpoint['url']}</a></td>
                <td>{endpoint['desc']}</td>
            </tr>
        """

    html += """
        </table>
    </body>
    </html>
    """

    return HttpResponse(html)
