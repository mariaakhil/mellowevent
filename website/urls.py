from django.urls import path

from .views import about, blog, blog_post, contact, gallery, home, services, work

urlpatterns = [
    path("", home, name="home"),
    path("about/", about, name="about"),
    path("services/", services, name="services"),
    path("our-work/", work, name="work"),
    path("gallery/", gallery, name="gallery"),
    path("blog/", blog, name="blog"),
    path("blog/<slug:slug>/", blog_post, name="blog_post"),
    path("contact/", contact, name="contact"),
]
