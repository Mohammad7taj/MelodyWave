from django.shortcuts import render
from ahang.models import Ahang, Author, Category 

def mosiqi(request):
    mosiqs = Ahang.objects.all().order_by('title') 
    return render(request, 'ahang/ahang.html', {'mosiqs': mosiqs})

def khan(request):
    khans = Author.objects.all()
    return render(request, 'ahang/khan.html', {'khans': khans})

def author_ahangs(request, author_id):
    author = Author.objects.get(id=author_id)
    ahangs = Ahang.objects.filter(author=author)
    return render(request, 'ahang/khan_ahang.html', {'author': author, 'ahangs': ahangs})

def zan(request):
    catgs = Category.objects.all()
    return render(request, 'ahang/category.html', {'catgs':catgs})

def cat_ahang(request, category_id):
    category = Category.objects.get(id=category_id)
    ahangs = Ahang.objects.filter(category=category)
    return render(request, 'ahang/cat_ahang.html', {'category': category, 'ahangs': ahangs})


