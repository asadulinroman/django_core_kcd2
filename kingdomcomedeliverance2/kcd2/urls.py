from django.urls import path
from kingdomcomedeliverance2 import settings
from . import views
from django.conf.urls.static import static

urlpatterns = [
    path('', views.index, name='home'),
    path('post/<int:post_id>/', views.show_post, name='post'),
    path('add_image/', views.add_image, name='add_image'),
    path('delete_image/', views.delete_image, name='delete_image'),
    path('category/<int:cat_id>/', views.show_category, name='category'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
