from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static

from film import views

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', views.base, name='base'),

    path('films/', views.film_list, name='film_list'),
    path('films/<int:film_id>/', views.film_detail, name='film_detail'),
    path('films/category/<int:category_id>/', views.films_category, name='films_category'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
