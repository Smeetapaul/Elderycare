"""
URL configuration for doctor project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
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
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static

from user import views

urlpatterns = [
    path('insertuserregistration', views.insertuserregistration, name='insertuserregistration'),
    path('', views.showindex, name='showindex'),
    path('insertuserlogin', views.insertuserlogin, name='insertuserlogin'),
    path('insertelderprofile', views.insertelderprofile, name='insertelderprofile'),
    path('insertcaregiverassignment', views.insertcaregiverassignment, name='insertcaregiverassignment'),
    path('inserthealthvitalrecord', views.inserthealthvitalrecord, name='inserthealthvitalrecord'),
    path('insertmedication', views.insertmedication, name='insertmedication'),
    path('insertmedicationreminder', views.insertmedicationreminder, name='insertmedicationreminder'),
    path('insertdoctorappointment', views.insertdoctorappointment, name='insertdoctorappointment'),
    path('inserthealthalert', views.inserthealthalert, name='inserthealthalert'),
    path('insertdailyactivitylog', views.insertdailyactivitylog, name='insertdailyactivitylog'),
    path('insertemergencycontact', views.insertemergencycontact, name='insertemergencycontact'),
    path('insertfeedback', views.insertfeedback, name='insertfeedback'),
    path('showuserregistration', views.showuserregistration, name='showuserregistration'),
    path('deluserregistration/<pk>', views.deluserregistration, name='deluserregistration'),
    path('showuserlogin', views.showuserlogin, name='showuserlogin'),
    path('deluserlogin/<pk>', views.deluserlogin, name='deluserlogin'),
    path('showelderprofile', views.showelderprofile, name='showelderprofile'),
    path('delelderprofile/<pk>', views.delelderprofile, name='delelderprofile'),
    path('showcaregiverassignment', views.showcaregiverassignment, name='showcaregiverassignment'),
    path('delcaregiverassignment/<pk>', views.delcaregiverassignment, name='delcaregiverassignment'),
    path('showhealthvitalrecord', views.showhealthvitalrecord, name='showhealthvitalrecord'),
    path('delhealthvitalrecord/<pk>', views.delhealthvitalrecord, name='delhealthvitalrecord'),
    path('showmedication', views.showmedication, name='showmedication'),
    path('delmedication/<pk>', views.delmedication, name='delmedication'),
    path('showmedicationreminder', views.showmedicationreminder, name='showmedicationreminder'),
    path('delmedicationreminder/<pk>', views.delmedicationreminder, name='delmedicationreminder'),
    path('showdoctorappointment', views.showdoctorappointment, name='showdoctorappointment'),
    path('deldoctorappointment/<pk>', views.deldoctorappointment, name='deldoctorappointment'),
    path('showhealthalert', views.showhealthalert, name='showhealthalert'),
    path('delhealthalert/<pk>', views.delhealthalert, name='delhealthalert'),
    path('showdailyactivitylog', views.showdailyactivitylog, name='showdailyactivitylog'),
    path('deldailyactivitylog/<pk>', views.deldailyactivitylog, name='deldailyactivitylog'),
    path('showemergencycontact', views.showemergencycontact, name='showemergencycontact'),
    path('delemergencycontact/<pk>', views.delemergencycontact, name='delemergencycontact'),
    path('showfeedback', views.showfeedback, name='showfeedback'),
    path('delfeedback/<pk>', views.delfeedback, name='delfeedback'),
    path('logcheck', views.logcheck, name='logcheck'),
    path('changepassword', views.changepassword, name='changepassword'),
    path('logout', views.logout, name='logout'),
    path('forgotpassword', views.forgotpassword, name='forgotpassword'),
    path('showcaretakerdashboard', views.showcaretakerdashboard, name='showcaretakerdashboard'),
    path('showuserdashboard', views.showuserdashboard, name='showuserdashboard'),



]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
