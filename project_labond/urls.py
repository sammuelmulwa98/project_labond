from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("admin/", admin.site.urls),

    #  Our apps' routes - Each app will have its own urls.py
    path('', include('core.urls')),  # Homepage & general pages
    path('accounts/', include('accounts.urls')),  # user accounts
    path('services/', include('services.urls')),  # services
    path('blog/', include('blog.urls')),  # blog
    path('feedback/', include('feedback.urls')),  # feedback
    path('notifications/', include('notifications.urls')),  # notifications
    path('contact/', include("contact.urls")),  # contact page
    path('legal/', include("legal.urls")),  # legal app
    path("newsletter/", include("newsletter.urls")),  # newsletter app
    path('tshirts/', include("tshirts.urls",)),  # t-shirts
    path('labond_team/', include("labond_team.urls",)),  # labond_team_list
]

# Development: serve media & static files
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    