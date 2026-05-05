from django.urls import path
from ahang.views import mosiqi, khan, author_ahangs , zan, cat_ahang

urlpatterns = [
    path('mosiqi/', mosiqi, name='mosaic'),
    path('khan/', khan, name='khan'),
    path('khan_ahang/<int:author_id>/', author_ahangs, name='ahkhan'),
    path('category/', zan, name='zhanr'),
    path('category/<int:category_id>/', cat_ahang, name='cat_ahang'),

]