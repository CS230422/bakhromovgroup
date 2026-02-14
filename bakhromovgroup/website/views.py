from django.shortcuts import render, redirect
from django.contrib import messages
from django.views.decorators.http import require_POST
from django.utils import translation
from django.utils.translation import gettext_lazy as _
from django.conf import settings
from .models import BrandProject, BlogPost, CurrentProject, ContactMessage

# Translatable service groups
SERVICE_GROUPS = [
    ("web", _("Websites")),
    ("smm", _("Social media")),
    ("ecom", _("E-commerce")),
    ("apps", _("Apps")),
    ("bots", _("Telegram bots")),
    ("acc", _("Accounting")),
]

def home(request):
    all_projects = BrandProject.objects.filter(is_active=True)

    brand_groups = []
    for key, label in SERVICE_GROUPS:
        items = [p for p in all_projects if p.category == key]
        if items:
            brand_groups.append(
                {
                    "key": key,
                    "label": str(label),  # Convert lazy translation to string
                    "items": items,
                }
            )

    return render(
        request,
        "website/home.html",
        {
            "brand_groups": brand_groups,
        },
    )


def about(request):
    return render(request, 'website/about.html')


def services(request):
    return render(request, 'website/services.html')


def service_websites(request):
    return render(request, 'website/services/service_websites.html')


def service_smm(request):
    return render(request, 'website/services/service_smm.html')


def service_ecommerce(request):
    return render(request, 'website/services/service_ecommerce.html')


def service_branding(request):
    return render(request, 'website/service_branding.html')


def portfolio(request):
    all_projects = BrandProject.objects.filter(is_active=True)

    brand_groups = []
    for key, label in SERVICE_GROUPS:
        items = [p for p in all_projects if p.category == key]
        if items:
            brand_groups.append(
                {
                    "key": key,
                    "label": str(label),
                    "items": items,
                }
            )

    return render(request, "website/portfolio.html", {"brand_groups": brand_groups})


def contact(request):
    if request.method == "POST":
        full_name = request.POST.get("full_name", "").strip()
        email = request.POST.get("email", "").strip()
        phone = request.POST.get("phone", "").strip()
        subject = request.POST.get("subject", "").strip()
        message_text = request.POST.get("message", "").strip()
        website_hp = request.POST.get("website", "").strip()  # honeypot

        # Basic validation
        if website_hp:
            # bots fill hidden fields
            return redirect("contact")

        if not full_name or not email or not message_text:
            messages.error(request, _("Please fill in your name, email, and message."))
            return redirect("contact")

        ContactMessage.objects.create(
            full_name=full_name,
            email=email,
            phone=phone,
            subject=subject,
            message=message_text,
            website=website_hp,
        )

        messages.success(request, _("Thank you! We received your message. We will contact you soon."))
        return redirect("contact")

    return render(request, "website/contact.html")


def service_apps(request):
    return render(request, 'website/services/service_apps.html')


def service_tg_bots(request):
    return render(request, "website/services/service_tg_bots.html")


def service_accounting(request):
    return render(request, "website/services/service_accounting.html")


TEAM_TITLES = {
    "development": _("Development Team Blog"),
    "smm": _("SMM Team Blog"),
    "accounting": _("Accounting Team Blog"),
}

def blog(request):
    team_filter = request.GET.get("team", "").strip().lower()

    active_project = CurrentProject.objects.filter(is_active=True).first()

    posts_qs = BlogPost.objects.filter(is_published=True)
    if team_filter in ("development", "smm", "accounting"):
        posts_qs = posts_qs.filter(team=team_filter)

    context = {
        "active_project": active_project,
        "posts": posts_qs[:18],  # show recent
        "team_filter": team_filter,
    }
    return render(request, "website/blog.html", context)

@require_POST
def change_language(request):
    """
    Custom language switcher that maintains the current page
    """
    language = request.POST.get('language', 'uz')
    next_url = request.POST.get('next', '/')
    
    # Validate language
    if language not in ['uz', 'ru', 'en']:
        language = 'uz'
    
    # Activate the language
    translation.activate(language)
    
    # Remove language prefix from next_url if it exists
    for lang_code, lang_name in settings.LANGUAGES:
        if next_url.startswith(f'/{lang_code}/'):
            next_url = next_url[len(f'/{lang_code}'):]
            break
    
    # Add new language prefix
    if language != settings.LANGUAGE_CODE:
        next_url = f'/{language}{next_url}'
    
    # Create response
    response = redirect(next_url)
    
    # Set language in session and cookie
    request.session['_language'] = language
    response.set_cookie(
        settings.LANGUAGE_COOKIE_NAME,
        language,
        max_age=settings.LANGUAGE_COOKIE_AGE if hasattr(settings, 'LANGUAGE_COOKIE_AGE') else 31536000,
        path=settings.LANGUAGE_COOKIE_PATH if hasattr(settings, 'LANGUAGE_COOKIE_PATH') else '/',
        domain=settings.LANGUAGE_COOKIE_DOMAIN if hasattr(settings, 'LANGUAGE_COOKIE_DOMAIN') else None,
    )
    
    return response
