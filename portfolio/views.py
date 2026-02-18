from django.shortcuts import render, get_object_or_404, redirect
from .models import (
    Project,
    Inquiry,
    BlogPost,
    CaseStudy,
    Testimonial,
    Service
)

# =========================
# HOME
# =========================
def home(request):
    featured_services = Service.objects.filter(is_featured=True)
    featured_projects = Project.objects.filter(is_featured=True)[:6]
    featured_testimonials = Testimonial.objects.filter(is_featured=True)[:6]
    latest_posts = BlogPost.objects.filter(published=True)[:3]

    context = {
        "featured_services": featured_services,
        "featured_projects": featured_projects,
        "featured_testimonials": featured_testimonials,
        "latest_posts": latest_posts,
    }

    return render(request, "home.html", context)


# =========================
# ABOUT
# =========================
def about(request):
    return render(request, "about.html")


# =========================
# PROJECTS LIST
# =========================
def projects(request):
    projects = Project.objects.all()
    return render(request, "projects.html", {"projects": projects})


# =========================
# PROJECT DETAIL
# =========================
def project_detail(request, slug):
    project = get_object_or_404(Project, slug=slug)
    return render(request, "project_detail.html", {"project": project})


# =========================
# BLOG LIST
# =========================
def blog(request):
    posts = BlogPost.objects.filter(published=True)
    return render(request, "blog.html", {"posts": posts})


# =========================
# BLOG DETAIL
# =========================
def blog_detail(request, slug):
    post = get_object_or_404(BlogPost, slug=slug, published=True)
    return render(request, "blog_detail.html", {"post": post})


# =========================
# CASE STUDIES LIST
# =========================
def case_studies(request):
    case_studies = CaseStudy.objects.select_related("project").all()
    return render(request, "case_studies.html", {"case_studies": case_studies})


# =========================
# CASE STUDY DETAIL
# =========================
def case_study_detail(request, id):
    case_study = get_object_or_404(CaseStudy, id=id)
    return render(request, "case_study_detail.html", {"case_study": case_study})


# =========================
# TESTIMONIALS
# =========================
def testimonials(request):
    testimonials = Testimonial.objects.all()
    return render(request, "testimonials.html", {"testimonials": testimonials})


# =========================
# CONTACT
# =========================
def contact(request):
    if request.method == "POST":
        Inquiry.objects.create(
            name=request.POST.get("name"),
            email=request.POST.get("email"),
            company=request.POST.get("company"),
            message=request.POST.get("message"),
            project_type=request.POST.get("project_type"),
            budget_range=request.POST.get("budget_range"),
        )
        return redirect("contact")

    return render(request, "contact.html")