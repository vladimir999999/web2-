from django.shortcuts import render, redirect
from .models import Video
# Create your views here.

def video_list(request):
    video = Video.objects.all()
    return render(request, "video_list.html", {"videos": video})

def video_create(request):
    if request.method == "POST":
        title = request.POST.get("title")
        embed_code = request.POST.get("embed-code")
        Video.objects.create(title = title, embed_code = embed_code)
        return redirect("video_list")
    return render(request, "video_create.html")

def video_likes(request):
     if request.method == "POST":
        video_id = request.POST.get("video_id")
        video = Video.objects.get(id = video_id)
        video.likes = video.likes + 1
        video.save()
        return redirect("video_list")