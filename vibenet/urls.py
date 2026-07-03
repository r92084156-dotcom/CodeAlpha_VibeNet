from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from social import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/', views.profile_view, name='profile'),
    path('post/<int:post_id>/like/', views.like_post, name='like_post'), # Like URL
    path('post/<int:post_id>/delete/', views.delete_post, name='delete_post'), # Delete URL
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)