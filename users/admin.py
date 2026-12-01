from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    # Добавляем наше поле role в отображение списка пользователей
    list_display = ('username', 'email', 'role', 'is_staff')

    # Добавляем поле role в форму редактирования существующего пользователя
    fieldsets = UserAdmin.fieldsets + (
        ('Дополнительные права', {'fields': ('role',)}),
    )

    # Добавляем поле role в форму создания нового пользователя
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Дополнительные права', {'fields': ('role',)}),
    )
