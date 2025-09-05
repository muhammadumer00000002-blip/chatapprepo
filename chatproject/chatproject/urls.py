"""
URL configuration for chatproject project.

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
from chatapp.views import *

urlpatterns = [ 
    path('admin/', admin.site.urls),
    path('signup/', SignupAPI.as_view() , name='Signup'),
    path('login/', LoginAPI.as_view(), name='login' ),
    path('logout/', LogoutAPI.as_view(), name='logout'),
    path('Checklogin/',CheckLogin.as_view() , name="checklogin"),
    path('getallusers/',GetALLUser.as_view() , name="getallusers"),
    path('createprivateroom/',CreatePrivateRoom.as_view() , name="CreatePrivateRoom"),
    path('sendmessage/',PostMessage.as_view() , name="sendmessage"),
    path('getmessage/<int:room>/',GetMessage.as_view() , name="getmessage"),
    path('newloginapi/',NewLoginAPI.as_view() , name="newloginapi"),
    path('newcreateprivateroom/',NewCreatePrivateRoom.as_view() , name="newcreateprivateroom")
    
    
    
]
