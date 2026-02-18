from django.contrib import admin
from .models import Service, Project, CaseStudy, BlogPost, Tag, Inquiry, Testimonial, SEOMeta


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_featured', 'display_order', 'created_at')
    prepopulated_fields = {"slug": ("title",)}
    list_filter = ('is_featured',)
    search_fields = ('title',)
    ordering = ('display_order',)


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'status', 'is_featured', 'created_at')
    prepopulated_fields = {"slug": ("title",)}
    list_filter = ('status', 'is_featured')
    search_fields = ('title',)


@admin.register(CaseStudy)
class CaseStudyAdmin(admin.ModelAdmin):
    list_display = ('project', 'client_type', 'created_at')
    search_fields = ('project__title', 'client_type')


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ('name',)


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ('title', 'published', 'created_at')
    prepopulated_fields = {"slug": ("title",)}
    list_filter = ('published', 'created_at')
    search_fields = ('title', 'tags__name')

@admin.register(Inquiry)
class InquiryAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('name', 'email')


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ('client_name', 'company', 'rating', 'is_featured', 'created_at')
    list_filter = ('is_featured', 'rating')
    search_fields = ('client_name', 'company')


@admin.register(SEOMeta)
class SEOMetaAdmin(admin.ModelAdmin):
    list_display = ('page_name', 'meta_title')
    search_fields = ('page_name', 'meta_title')