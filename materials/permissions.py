from rest_framework import permissions


class IsOwnerOrAdminOrReadOnly(permissions.BasePermission):
    def has_permission(self, request, view):
        # Разрешаем только авторизованным
        if not request.user or not request.user.is_authenticated:
            return False

        # Чтение (GET) разрешено всем авторизованным
        if request.method in permissions.SAFE_METHODS:
            return True

        # Создание/изменение/удаление разрешено только админу или преподавателю
        return request.user.role in ["admin", "teacher"] or request.user.is_superuser

    def has_object_permission(self, request, view, obj):
        # Чтение конкретного объекта разрешено всем
        if request.method in permissions.SAFE_METHODS:
            return True
        # Админ может всё
        if request.user.role == "admin" or request.user.is_superuser:
            return True
        # Преподаватель может редактировать только СВОИ курсы/материалы
        if hasattr(obj, "owner"):
            return obj.owner == request.user
        if hasattr(obj, "course"):
            return obj.course.owner == request.user
        return False
