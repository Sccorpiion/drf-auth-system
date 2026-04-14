from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.
# 1. Модель пользователя (с логином по email)
class User(AbstractUser):
    email = models.EmailField(unique=True)
    is_active = models.BooleanField(default=True)#мягкое удаление

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.email})"

# 2. Модель Роли (например: Админ, Редактор, Модератор)
class Role(models.Model):
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        verbose_name = 'Роль'
        verbose_name_plural = 'Роли'

    def __str__(self):
        return self.name

# 3. Связующая модель: Пользователь <-> Роль (ManyToMany)
class UserPoles(models.Model):
    '''
    Связывает пользователя с его ролями.
    Название "Poles" (Полюса) взято из вашего кода, обычно называют UserRole.
    '''
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Пользователь')
    role = models.ForeignKey(Role, on_delete=models.CASCADE, verbose_name='Роль')

    def __str__(self):
        return f"{self.user} -> {self.role}"

# 4. Модель Поста (сущность, к которой ограничиваем доступ)
class Post(models.Model):
    '''Модель для постов'''
    title = models.CharField(max_length=100, verbose_name='Заголовок')
    content = models.TextField(verbose_name='Содержание')
    author = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Автор')
    created = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Пост'
        verbose_name_plural = 'Посты'

# 5. Модель Прав Доступа (Гранулярные права)
class AccessRole(models.Model):
    """
    Таблица связей между Ролью и Конкретным Постом.
    Хранит разрешения для этой связки.
    """
    # 1. Связь с Ролью
    role = models.ForeignKey('Role', on_delete=models.CASCADE, verbose_name='Роль')
    # 2. Новая связь с Постом
    post = models.ForeignKey('Post', on_delete=models.CASCADE, null=True, blank=True, verbose_name='Пост')

    # Основные разрешения (CRUD)
    read_permission = models.BooleanField(default=False, verbose_name='Чтение')
    create_permission = models.BooleanField(default=False, verbose_name='Создание')
    update_permission = models.BooleanField(default=False, verbose_name='Изменение')
    delete_permission = models.BooleanField(default=False, verbose_name='Удаление')

    # Расширенные разрешения (владелец объекта)
    read_all_permission = models.BooleanField(default=False, verbose_name='Чтение всех')
    update_all_permission = models.BooleanField(default=False, verbose_name='Изменение всех')
    delete_all_permission = models.BooleanField(default=False, verbose_name='Удаление всех')


    class Meta:
        unique_together = ('role', 'post') # для NULL будет только одна запись с post=NULL на роль
        verbose_name = 'Правило доступа к объекту'
        verbose_name_plural = 'Правила доступа к объектам'


    def __str__(self):
        return f"{self.role} -> {self.post}"