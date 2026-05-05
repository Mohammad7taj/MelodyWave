from django.shortcuts import render
from ahang.models import Ahang, Author, Category
import random


def home(request):

    latest_songs = Ahang.objects.all().order_by('-id')[:20]
    popular_songs = Ahang.objects.all().order_by('?')[:5]
    categories = Category.objects.all()


    all_authors = list(Author.objects.filter(ahang__isnull=False).distinct())
    random.shuffle(all_authors)
    random_authors = all_authors[:5]


    return render(request, 'home/home.html', {
        'latest_songs': latest_songs,
        'popular_songs': popular_songs,
        'categories': categories,
        'random_authors': random_authors, 
    })
