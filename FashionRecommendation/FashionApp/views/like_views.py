from django.shortcuts import redirect
from django.contrib import messages


def like_product(request):
    if request.method == "POST":
        pid = request.POST.get("product_id")

        if pid and pid.isdigit():
            pid = int(pid)
            liked = request.session.get("liked_products", [])

            if pid not in liked:
                liked.append(pid)

            request.session["liked_products"] = liked
            messages.success(request, "❤️ Added to Favorites!")

    return redirect(request.META.get("HTTP_REFERER", "/"))


def remove_liked(request):
    if request.method == "POST":
        pid = request.POST.get("product_id")

        if pid and pid.isdigit():
            pid = int(pid)
            liked = request.session.get("liked_products", [])

            if pid in liked:
                liked.remove(pid)

            request.session["liked_products"] = liked
            request.session.modified = True

    return redirect("analyze_user")
