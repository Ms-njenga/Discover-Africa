from django.urls import path
from myapp import views
urlpatterns = [
    path('',views.index,name='index'),
    path('contact/',views.contact,name='contact'),

    path('destination/',views.destination,name='destination'),
    path('experience/',views.experience,name='experience'),
    path('about/',views.about,name='about'),
]