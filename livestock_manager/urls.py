"""
URL configuration for livestock_manager project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static

from livestock import views as livestock_views
from owners import views as owner_views
from health import views as health_views
from breeding import views as breeding_views

urlpatterns = [
    path('admin/', admin.site.urls),
    
    path('', livestock_views.dashboard, name='dashboard'),
    
    path('livestock/', livestock_views.livestock_list, name='livestock_list'),
    path('livestock/<int:pk>/', livestock_views.livestock_detail, name='livestock_detail'),
    path('livestock/add/', livestock_views.livestock_create, name='livestock_create'),
    path('livestock/<int:pk>/edit/', livestock_views.livestock_edit, name='livestock_edit'),
    path('livestock/<int:pk>/delete/', livestock_views.livestock_delete, name='livestock_delete'),
    
    path('owners/', owner_views.owner_list, name='owner_list'),
    path('owners/<int:pk>/', owner_views.owner_detail, name='owner_detail'),
    path('owners/add/', owner_views.owner_create, name='owner_create'),
    path('owners/<int:pk>/edit/', owner_views.owner_edit, name='owner_edit'),
    
    path('health/', health_views.health_records, name='health_records'),
    path('health/record/<int:livestock_pk>/add/', health_views.health_record_create, name='health_record_create'),
    path('health/vaccination/<int:livestock_pk>/add/', health_views.vaccination_create, name='vaccination_create'),
    path('health/weight/<int:livestock_pk>/add/', health_views.weight_record_create, name='weight_record_create'),
    
    path('breeding/', breeding_views.breeding_records, name='breeding_records'),
    path('breeding/add/', breeding_views.breeding_record_create, name='breeding_record_create'),
    path('breeding/<int:pk>/', breeding_views.breeding_record_detail, name='breeding_record_detail'),
    
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
