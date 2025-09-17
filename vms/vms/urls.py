"""
URL configuration for vms project.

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
# from  vowner import views
# from adm import views



# urlpatterns = [
#     path('admin/', admin.site.urls),
#     path('customer/create/', views.create_customer, name='create_customer'),
#     # path('customer/<int:pk>/', views.customer_detail, name='customer_detail'),
#     #  path('customers/', views.customer_detail, name='customer_list'),
#      path('',views.home),
#     path('login/', views.login_view, name='login'),
#     path('logout/', views.logout_view, name='logout'),
#     # path('add-mechanic/', views.create_mechanic, name='create_mechanic'),
#     path('ad/view-users/', views.view_registered_users, name='view_users')
# ]
from vowner import views as vowner_views
from adm import views as adm_views
from mechanic import views as mech

urlpatterns = [
    path('admin/', admin.site.urls),
    path('customer/create/', vowner_views.create_customer, name='create_customer'),
    path('', vowner_views.home,name='home'),
    path('/about', vowner_views.about,name='about'),
    path('/service', vowner_views.service,name='service'),
    path('/contact', vowner_views.contact,name='contact'),
    path('/reg',vowner_views.register,name='register'),
    path('login/', vowner_views.login_view, name='login'),
    # path('logout/', vowner_views.logout_view, name='logout'),
    path('ad/view-users/', adm_views.view_registered_users, name='view_users'),
    path('/a',adm_views.reg,name='back'),
    path('a/customers/', adm_views.admin_view_customers, name='admin_view_customers'),
    path('add/customers/approve/<int:user_id>/', adm_views.approve_customer, name='approve_customer'),
    path('adm/customers/delete/<int:user_id>/', adm_views.delete_customer, name='delete_customer'),
    path('register_mechanic/', mech.register_mechanic, name='register_mechanic'),
    path('view_mechanics/', mech.view_mechanics, name='view_mechanics'),
    path('ad/mechanics/', adm_views.admin_view_mechanics, name='admin_view_mechanics'),
    path('ad/mechanics/approve/<int:user_id>/', adm_views.approve_mechanic, name='approve_mechanic'),
    path('ad/mechanics/delete/<int:user_id>/', adm_views.delete_mechanic, name='delete_mechanic'),
    path('h/m',mech.mhome,name='mhome'),
    path('c/h',vowner_views.chome,name='chome'),
    path('customer/edit/', vowner_views.edit_customer, name='edit_customer'),
    path('create-service-request/', vowner_views.service_request, name='service_request'),
    path('service-requests/', adm_views.admin_view_service_requests, name='admin_service_requests'),
    path('m/service-requests/', mech.mechanic_view_service_requests, name='mechanic_service_requests'),
    path('ad/service-requests/', adm_views.admin_view_service_requests, name='admin_service_requests'),
    path('feedback/', vowner_views.give_feedback, name='give_feedback'),
    path('ad/feedbacks/', adm_views.admin_feedback_list, name='admin_feedback_view'),
    path('ad/assign-meeting/', adm_views.assign_meeting, name='assign_meeting'),
    path('mechanic/meetings/', mech.view_mechanic_meetings, name='mechanic_meetings'),
    path('mechanic/attendance/', mech.mark_attendance, name='mark_attendance'),
    path('ad/attendances/', adm_views.admin_view_attendances, name='admin_view_attendances'),
    path('mechanic/assigned/', mech.mechanic_assigned_services, name='mechanic_assigned_services'),
    path('mechanic/services/', mech.mechanic_assigned_services_update, name='mechanic_assigned_services_update'),
    path('adm/service-requests/', adm_views.admin_service_requests, name='admin_serviceupdated'),
    path('service/update/', vowner_views.vownerservice_updated, name='serviceupdated'),
    path('owner/history/', vowner_views.service_history, name='service_history'),
    path('service-history/', adm_views.admin_service_history, name='admin_service_history'),



]



