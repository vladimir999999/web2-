"""
URL configuration for config project.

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
from django.urls import path
from Core.views import magic_number
from django.conf.urls.static import static
from blog.views import posts_list
from playlist.views import video_list, video_create, video_likes

urlpatterns = [
    path('admin/', admin.site.urls),
    path('magic_number', magic_number),
    path('blog/posts_list.html',posts_list),
    path('video_list', video_list, name="video_list"),
    path('video_list/video_create', video_create, name="video_create"),
    path('video_list/video_likes', video_likes, name="video_likes")
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root = settings.MEDIA_ROOT)