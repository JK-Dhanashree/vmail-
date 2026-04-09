from django.urls import path
from . import views, chatbot_views

urlpatterns = [
    path('',           views.home,         name='home'),
    path('home/',      views.home,         name='home_page'),
    path('menu/',      views.menu,         name='menu'),
    path('inbox/',     views.inbox,        name='inbox'),
    path('sent/',      views.sent_emails,  name='sent_emails'),
    path('trash/',     views.trash_emails, name='trash_emails'),
    path('compose/',   views.compose,      name='compose'),
    path('read-emails/', views.read_emails,  name='read_emails'),
    path('voice-login/', views.voice_login,  name='voice_login'),
    # AI Voice Chatbot
    path('chatbot/',     chatbot_views.chatbot_page, name='chatbot'),
    path('chatbot/api/', chatbot_views.chatbot_api,  name='chatbot_api'),
]
