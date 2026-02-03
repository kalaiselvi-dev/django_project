"""
URL configuration for project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from newapp.views import Signup,login,ViewData,SendRequest,RespondRequest,FriendsList,PendingList



urlpatterns = [
    path('admin/', admin.site.urls),
    path("signup/",Signup.as_view()),
    path("login/",login.as_view(),name="login"),
    path("viewdata/",ViewData.as_view()),
    path("sendrequest/<int:id>/",SendRequest.as_view()),
    path("respond/<int:id>/",RespondRequest.as_view()),
    path("friend/",FriendsList.as_view()),
    path("pending/",PendingList.as_view())
    
    
]
