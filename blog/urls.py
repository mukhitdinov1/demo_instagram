from django.urls import path
from . import views


urlpatterns = [
    path('',views.instagram_list,name='instagram_list'),
    path('instagrams/<slug:slug>/',views.instagram_detail,name='instagram_detail'),
]
