from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404

from .models import Profile, Post


def profile(request):
    profile_obj, _ = Profile.objects.get_or_create(
        id=1,
        defaults={
            "full_name": "Alex Morgan",
            "username": "alexmorgan",
            "bio": "Photographer · Traveler · Coffee lover",
            "location": "San Francisco, California",
        },
    )

    if request.method == "POST" and request.FILES.get("profile_picture"):
        profile_obj.profile_picture = request.FILES["profile_picture"]
        profile_obj.save()
        messages.success(request, "Profile picture updated successfully!")
        return redirect("profile")

    if request.method == "POST" and request.POST.get("post_content", "").strip():
        Post.objects.create(
            profile=profile_obj,
            content=request.POST["post_content"].strip(),
        )
        messages.success(request, "Post published successfully!")
        return redirect("profile")

    if request.method == "POST" and request.POST.get("action") == "edit_profile":
        profile_obj.full_name = request.POST.get("full_name", profile_obj.full_name).strip() or profile_obj.full_name
        profile_obj.username = request.POST.get("username", profile_obj.username).strip() or profile_obj.username
        profile_obj.bio = request.POST.get("bio", profile_obj.bio).strip()
        profile_obj.location = request.POST.get("location", profile_obj.location).strip()
        if request.FILES.get("cover_photo"):
            profile_obj.cover_photo = request.FILES["cover_photo"]
        profile_obj.save()
        messages.success(request, "Profile updated successfully!")
        return redirect("profile")

    return render(request, "profile_app/profile.html", {
        "profile": profile_obj,
        "posts": Post.objects.filter(profile=profile_obj),
    })


def delete_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    if request.method == "POST":
        post.delete()
        messages.success(request, "Post deleted.")
    return redirect("profile")
