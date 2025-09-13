from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    # tasks
    path('', views.task_list, name='task_list'),
    path('', views.home, name='home'),
    path('create/', views.task_create, name='task_create'),
    path('edit/<int:pk>/', views.task_update, name='task_update'),
    path('delete/<int:pk>/', views.task_delete, name='task_delete'),
    path('profile/', views.profile_view, name='profile'),
    path("profile/edit/", views.edit_profile, name="editprofile"),
    path('tasks/', views.task_list, name='task_list'),
    # auth
    path('signup/', views.signup_view, name='signup'),
    path('login/', auth_views.LoginView.as_view(template_name='todo_app/authentication.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),

    # password reset (auth templates will reuse your reset/find pages)
    path('password-reset/', auth_views.PasswordResetView.as_view(
        template_name='todo_app/resetPassword.html'), name='password_reset'),
    path('password-reset/done/', auth_views.PasswordResetDoneView.as_view(
        template_name='todo_app/findAccount.html'), name='password_reset_done'),
    path('reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(
        template_name='todo_app/resetPassword.html'), name='password_reset_confirm'),
    path('reset/done/', auth_views.PasswordResetCompleteView.as_view(
        template_name='todo_app/authentication.html'), name='password_reset_complete'),

    # categories
    path('categories/', views.category_list, name='category_list'),
    path('categories/<slug:slug>/', views.category_detail, name='category_detail'),

    # status pages
    path('completed/', views.completed_tasks, name='completed_tasks'),
    path('running/', views.running_tasks, name='running_tasks'),

    # notifications
    path('notifications/', views.notifications_view, name='notifications'),

]
