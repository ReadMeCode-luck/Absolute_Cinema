"""
URL configuration for DjangoProject311 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.conf import settings
from django.contrib import admin
from . import views
from django.urls import path,include
from debug_toolbar.toolbar import debug_toolbar_urls
from django.conf.urls.static import static

urlpatterns = [
                path('', views.index, name='index'),
                path('admin/', admin.site.urls),
                path('api/movies/', views.get_movies_data, name='api_movies'),
                path('api/movie/<int:movie_id>/', views.get_movie_detail, name='api_movie_detail'),
                path('tickets/', views.ticket_cinema, name='tickets'),
              ] + debug_toolbar_urls()
urlpatterns += [
    path('', include('django.contrib.auth.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
