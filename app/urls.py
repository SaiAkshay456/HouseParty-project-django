from django.urls import path
from . import views
urlpatterns=[
    path("",views.appHome),
    path("message/",views.messageMe)
]