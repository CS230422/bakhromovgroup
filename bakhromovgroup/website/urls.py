from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('services/', views.services, name='services'),

    path('services/websites/', views.service_websites, name='service_websites'),
    path('services/smm/', views.service_smm, name='service_smm'),
    path('services/ecommerce/', views.service_ecommerce, name='service_ecommerce'),
    path('services/apps/', views.service_apps, name='service_apps'),
    path("services/telegram-bots/", views.service_tg_bots, name="service_tg_bots"),
    path("services/accounting/", views.service_accounting, name="service_accounting"),
    path('services/branding/', views.service_branding, name='service_branding'),

    path('portfolio/', views.portfolio, name='portfolio'),
    path('blog/', views.blog, name='blog'),
    path('contact/', views.contact, name='contact'),

    path('change-language/', views.change_language, name='change_language'),
]


