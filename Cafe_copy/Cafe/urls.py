"""
URL configuration for Cafe project.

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
from django.urls import path
from cafe1 import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.Home.as_view(),name='home'),
    path('item/<int:pk>/',views.ItemView.as_view(),name='item'),
    path('signup',views.Signup.as_view(),name='signup'),
    path('verify',views.otp_verification.as_view(),name='verify'),
    path('signin', views.Signin.as_view(), name='signin'),
    path('signout', views.Signout.as_view(), name='signout'),
    path('gallery', views.GalleryView.as_view(), name='gallery'),
    path('reservation', views.Reservation.as_view(), name='reservation'),

]

from django.conf.urls.static import static
from django.conf import settings
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)