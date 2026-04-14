from django.contrib import admin
from .models import User, Post, Role, AccessRole, UserPoles  # Добавь сюда все свои модели

# --- Простая регистрация (то, что у тебя уже есть) ---
admin.site.register(User)
admin.site.register(Role)
admin.site.register(UserPoles)
@admin.register(AccessRole)
class AccessRoleAdmin(admin.ModelAdmin):
    list_display = ('role', 'post', 'read_permission', 'create_permission',
                    'update_permission', 'delete_permission',
                    'read_all_permission', 'update_all_permission', 'delete_all_permission')
    list_filter = ('role', 'post')
    search_fields = ('role__name', 'post__title')
admin.site.register(Post)