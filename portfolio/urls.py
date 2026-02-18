from django.urls import path
from . import views

urlpatterns = [

    # HOME
    path("", views.home, name="home"),

    # ABOUT
    path("about/", views.about, name="about"),

    # PROJECTS
    path("projects/", views.projects, name="projects"),
    path("projects/<slug:slug>/", views.project_detail, name="project_detail"),

    # BLOG
    path("blog/", views.blog, name="blog"),
    path("blog/<slug:slug>/", views.blog_detail, name="blog_detail"),

    # CASE STUDIES
    path("case-studies/", views.case_studies, name="case_studies"),
    path("case-studies/<slug:slug>/", views.case_study_detail, name="case_study_detail"),

    # TESTIMONIALS
    path("testimonials/", views.testimonials, name="testimonials"),

    # CONTACT
    path("contact/", views.contact, name="contact"),
]