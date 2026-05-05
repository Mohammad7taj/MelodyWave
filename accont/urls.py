from django.urls import path
from accont.views import login_view, logout_view , register , hes , admin, admin1, admin2, admin3


urlpatterns = [

    path('login/', login_view, name='log'),
    path('logout/', logout_view, name='logout'),
    path('register/', register, name='register' ),
    path('hes/', hes , name='hes'),
    path('admin/', admin , name='admin'),
    path('admin/', admin1 , name='admin1'),
    path('adminahang/',admin1, name='admin_ahang'),
    path('adminauthor/', admin2, name='admin_author'),
    path('admincategory/', admin3, name='admin_category'),

]



