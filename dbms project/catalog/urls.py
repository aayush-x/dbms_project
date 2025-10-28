from django.urls import path
from . import views


urlpatterns = [
    path('', views.home, name='home'),
    path('catalog/', views.catalog_list, name='catalog_list'),
    path('member/', views.member_dashboard, name='member_dashboard'),
    path('borrow/<str:book_id>/', views.borrow_book, name='borrow_book'),
    path('return/<int:record_id>/', views.return_book, name='return_book'),
    path('request/', views.create_request, name='create_request'),
    path('feedback/', views.create_feedback, name='create_feedback'),
]


