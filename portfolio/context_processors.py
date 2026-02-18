from .models import SEOMeta

def seo_meta(request):
    try:
        page_name = request.resolver_match.url_name
        seo = SEOMeta.objects.filter(page_name=page_name).first()
    except:
        seo = None

    return {
        "seo": seo
    }

'portfolio.context_processors.seo_meta',