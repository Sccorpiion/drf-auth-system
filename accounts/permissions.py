
from rest_framework import permissions

from accounts.models import AccessRole, UserPoles

class IsAdminUser(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        return request.user.is_authenticated and request.user.is_superuser

class GlobalPostPermission(permissions.BasePermission):
    def has_permission(self, request, view):
        user = request.user
        if not user.is_authenticated:
            return False
        role_ids = UserPoles.objects.filter(user=user).values_list('role_id', flat=True)
        if not role_ids:
            return False
        # Ищем глобальные правила (post__isnull=True)
        rules = AccessRole.objects.filter(role_id__in=role_ids, post__isnull=True)
        method = request.method
        if method == 'GET':
            return rules.filter(read_all_permission=True).exists()
        elif method == 'POST':
            return rules.filter(create_permission=True).exists()
        elif method in ('PUT', 'PATCH'):
            return True
            return rules.filter(update_all_permission=True).exists()
        elif method == 'DELETE':
            return rules.filter(delete_all_permission=True).exists()
        return False

    def has_object_permission(self, request, view, obj):
        return self.has_permission(request, view)

class OwnPostPermission(permissions.BasePermission):
    def has_permission(self, request, view):
        user = request.user
        if not user.is_authenticated:
            return False
        role_ids = UserPoles.objects.filter(user=user).values_list('role_id', flat=True)
        if not role_ids:
            return False
        # Для создания поста нужно глобальное create_permission (пост ещё не существует)
        if request.method == 'POST':
            # Проверяем глобальные правила (post__isnull=True) с create_permission
            return AccessRole.objects.filter(role_id__in=role_ids, post__isnull=True, create_permission=True).exists()
        return True  # остальное проверим в has_object_permission

    def has_object_permission(self, request, view, obj):
        user = request.user
        role_ids = UserPoles.objects.filter(user=user).values_list('role_id', flat=True)

        if not role_ids:
            return False
        # Ищем правило для конкретного поста (post = obj)
        rules = AccessRole.objects.filter(role_id__in=role_ids, post=obj).first()
        if not rules:
            return False
        method = request.method
        if method == 'GET':
            return rules.read_permission and obj.author == user
        elif method in ('PUT', 'PATCH'):
            return rules.update_permission and obj.author == request.user

        elif method == 'DELETE':
            return rules.delete_permission and obj.author == user
        return False
