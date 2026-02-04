from django.contrib import admin
from django.urls import path, include  # We added 'include' here
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # This line connects your main project to your app's specific URLs
    path('', include('accounts.urls')), 
]

# This block is required to display Profile Pictures
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)