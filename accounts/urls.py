from django.urls import path, include
from rest_framework_simplejwt.views import TokenRefreshView
from rest_framework.routers import DefaultRouter
from .views import PostViewSet, RoleViewSet, AccessRoleViewSet
from . import views

router = DefaultRouter()
router.register(r'posts', PostViewSet, basename='post')
router.register(r'admin/roles', RoleViewSet, basename='admin-roles')
router.register(r'admin/access-rules', AccessRoleViewSet, basename='admin-access-rules')
urlpatterns = [
    path('', include(router.urls)),

    path('register/', views.RegisterAPIView.as_view(), name='register'),
    path('login/', views.LoginAPIView.as_view(), name='login'),
    path('logout/', views.LogoutAPIView.as_view(), name='logout'),
    path('profile/', views.ProfileAPIView.as_view(), name='profile'),
    path('delete/', views.DeleteAccountAPIView.as_view(), name='delete_account'),
]