from django.urls import path
from .views import BBLoginView, HomeTemplateView, BBLogoutView, RegisterUserView, ProfileView, ExamView, ResultView

urlpatterns = [
    path('', HomeTemplateView.as_view(), name='home'),
    path('login/', BBLoginView.as_view(), name='login'),
    path('logout/', BBLogoutView.as_view(), name='logout'),
    path('register/', RegisterUserView.as_view(), name='register'),
    path('profile/', ProfileView.as_view(), name='profile'),
    path('exam/<int:ticket_number>/', ExamView.as_view(), name='exam'),
    path('result/', ResultView.as_view(), name='result'),
]
