"""
URL configuration for seed_bridge project.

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

from myapp import views

urlpatterns = [
    path('login_get/', views.login_get),
    path('home/', views.home),
    path('home_get/', views.home_get),
    path('add_expert_get/', views.add_expert_get),
    path('edit_expert_get/<id>', views.edit_expert_get),
    path('accept_investor/<id>', views.accept_investor),
    path('reject_investor/<id>', views.reject_investor),
    path('accept_user/<id>', views.accept_user),
    path('reject_user/<id>', views.reject_user),
    path('view_complaint/', views.view_complaint),
    path('send_complaint_reply_post/', views.send_complaint_reply_post),
    path('send_reply_complaint/<id>', views.send_reply_complaint),
    path('send_reply_post/',views.send_reply_post),
    path('verify_investor/', views.verify_investor),
    path('verify_user/', views.verify_user),
    path('view_expert_get/', views.view_expert),
    path('view_feedback/', views.view_feedback),
    path('view_ideas/',views.view_ideas),
    path('login_post/', views.login_post),
    path('add_expert_post/', views.add_expert_post),
    path('edit_expert_post/', views.edit_expert_post),
    path('delete_expert_get/<id>', views.delete_expert_get),

    path('home_expert/', views.home_expert),
    path('expertdashboard/', views.expertdashboard),
    path('view_startup_get/', views.view_startup_get),
    path('view_scheme_get/', views.view_scheme_get),
    path('view_doubt_get/', views.view_doubt_get),
    path('view_send_reply_get/<id>', views.send_reply_get),
    path('view_send_reply_post/<id>', views.send_reply_post),
    path('send_notification_get/', views.send_notification_get),
    path('sendnotificationpost/', views.sendnotificationpost),
    path('add_startup_get/', views.add_startup_get),
    path('view_edit_startup_get/<id>', views.edit_startup_get),
    path('add_scheme_get/', views.add_scheme_get),
    path('view_edit_scheme_get/<id>', views.edit_scheme_get),
    path('delete_startup/<id>/', views.delete_startup),
    path('ExpertViewNotification/', views.ExpertViewNotification),
    path('AddStartupPost/', views.AddStartupPost),
    path('AddSchemePost/', views.AddSchemePost),
    path('ReplyDoubtPost/', views.ReplyDoubtPost),
    path('delete_scheme/<id>/', views.delete_scheme),
    path('delete_notification/<id>/', views.delete_notification),



    path('InvestorRegister/', views.InvestorRegister),
    path('homeinvestor/', views.homeinvestor),
    path('investordashboard/', views.investordashboard),
    path('viewprofile/', views.viewprofile),
    path('editprofile/', views.editprofile),
    path('editprofile_post/', views.editprofile_post),
    path('investordetail/', views.investordetail),
    path('viewoffer/<id>', views.viewoffer),
    path('sendoffer/', views.sendoffer),
    path('sendofferpost/', views.sendofferpost),
    # path('send_complaint/', views.send_complaint),
    # path('sendcomplaintpost/', views.sendcomplaintpost),
    path('viewreply_investor/', views.viewreply_investor),
    path('investorviewfeedback/', views.investorviewfeedback),
    path('investor_send_complaint/',views.investor_send_complaint),
    path('investor_sendcomplaintpost/',views.investor_sendcomplaintpost),
    path('viewrecommendation_get/',views.viewrecommendation_get),
    path('viewstartup_request/',views.viewstartup_request),
    path('accept_request/<id>',views.accept_request),
    path('reject_request/<id>',views.reject_request),
    path('investorview_expert/',views.investorview_expert),
    path('investorview_startup/',views.investorview_startup),
    path('expertview_startup/',views.expertview_startup),
    path('expertview_Investor/',views.expertview_Investor),




    #path('user_view_expert/', views.user_view_expert),
    path('userRegister/', views.userRegister),
    path('home_user/', views.home_user),
    path('userdashboard/', views.userdashboard),
    path('viewscheme/', views.viewscheme),
    path('viewNotification/', views.viewNotification),
    path('viewdoubts/<id>', views.viewdoubts),
    path('user_ask_doubt/', views.user_ask_doubt),
    path('user_ask_doubt_post/', views.user_ask_doubt_post),
    path('addideas/', views.addideas),
    path('addideapost/', views.addideapost),
    path('editideas/<id>', views.editideas),
    path('editideapost/<id>', views.editideapost),
    path('deleteidea/<id>', views.deleteidea),
    path('viewideas/', views.viewideas),
    path('sendfeedback/<id>', views.sendfeedback),
    path('sendfeedbackpost/', views.sendfeedbackpost),
    path('viewfeedback/', views.viewfeedback),
    path('view_reply/', views.view_reply),
    path('sendcomplaint/', views.sendcomplaint),
    path('sendcomplaintpost/', views.sendcomplaintpost),
    path('viewinvestor/', views.viewinvestor),
    path('add_skill/', views.add_skill),
    path('addskillpost/', views.addskillpost),
    path('view_skill/', views.view_skill),
    path('edit_skill/<id>/', views.edit_skill),
    path('editskillpost/', views.editskillpost),
    path('deleteskill/<id>/', views.deleteskill),
    path('view_recommendation_get/', views.view_recommendation_get),
    path('view_offers/', views.view_offers),
    path('send_requestpost/<id>', views.send_requestpost),
    path('send_request/<id>', views.send_request),
    path('viewrequest_status/', views.viewrequest_status),
    path('acceptoffer_request/<id>', views.acceptoffer_request),
    path('rejectoffer_request/<id>', views.rejectoffer_request),
    path("chatbot/", views.chatbot, name="chat"),
    path("chatbot_response/", views.chatbot_response, name="chatbot_response"),
    path('home_chatbot/', views.home_chatbot),
    path('chat_with_user/<rid>/<rname>', views.chat_with_user),
    path('chat_api/', views.chat_api),
    path('userviewexpert/',views.userviewexpert),
    path('forgot_password_send_otp/', views.forgot_password_send_otp),
    path('verify_otp_and_reset/', views.verify_otp_and_reset),

    # path('askdoubts/<id>', views.askdoubts),
    # path('askdoubtpost/', views.askdoubtpost),






]
