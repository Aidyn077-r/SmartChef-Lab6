from django.urls import path
from . import views
urlpatterns=[path('',views.index,name='index'),path('save/',views.save,name='save'),path('saved/',views.saved,name='saved'),path('cook/',views.cooking,name='cook'),path('cook/<int:pk>/',views.cooking,name='cook_saved')]
