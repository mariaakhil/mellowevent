from django.http import Http404
from django.shortcuts import render

from ..models import (
    AboutPage, AboutReason, ApproachPoint, BlogPost, GalleryCategory, GalleryPhoto, GallerySection, HeroSection, HeroSlide, HeroStat,
    HeroTickerItem, Project, Service, WhyReason, WhySection, WorkSection,
)


def home(request):
    strip = list(GalleryPhoto.objects.filter(is_active=True, home_order__isnull=False).order_by("home_order"))
    half = (len(strip) + 1) // 2
    return render(request, "index.html", {
        "page": "home",
        "hero": HeroSection.objects.first(),
        "slides": HeroSlide.objects.filter(is_active=True),
        "stats": HeroStat.objects.filter(is_active=True),
        "ticker": HeroTickerItem.objects.filter(is_active=True),
        "projects": Project.objects.filter(is_active=True).prefetch_related("photos"),
        "reel_one": strip[:half],
        "reel_two": strip[half:],
        "posts": BlogPost.objects.filter(is_published=True),
        "services": Service.objects.filter(is_active=True),
        "why": WhySection.objects.first(),
        "work_text": WorkSection.objects.first(),
        "gallery_text": GallerySection.objects.first(),
        "reasons": WhyReason.objects.filter(is_active=True),
    })


def about(request):
    return render(request, "about.html", {
        "page": "about",
        "about": AboutPage.objects.first(),
        "reasons": AboutReason.objects.filter(is_active=True),
    })


def services(request):
    return render(request, "services.html", {"page": "services", "services": Service.objects.filter(is_active=True)})


def work(request):
    return render(request, "work.html", {
        "page": "work",
        "work_text": WorkSection.objects.first(),
        "approach": ApproachPoint.objects.filter(is_active=True),
        "projects": Project.objects.filter(is_active=True).prefetch_related("photos"),
    })


def gallery(request):
    return render(request, "gallery.html", {
        "page": "gallery",
        "gallery_text": GallerySection.objects.first(),
        "categories": GalleryCategory.objects.filter(is_active=True),
        "photos": GalleryPhoto.objects.filter(is_active=True, category__is_active=True).select_related("category"),
    })


def blog(request):
    return render(request, "blog.html", {"page": "blog", "posts": BlogPost.objects.filter(is_published=True)})


def blog_post(request, slug):
    posts = list(BlogPost.objects.filter(is_published=True))
    post = next((p for p in posts if p.slug == slug), None)
    if post is None:
        raise Http404
    others = [p for p in posts if p.pk != post.pk]
    return render(request, "blog-post.html", {"page": "blog", "post": post, "next_post": others[0] if others else None})
