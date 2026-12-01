from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from users.models import User


class CourseAPITestCase(APITestCase):
    def setUp(self):
        # Создаем тестового преподавателя (Владельца курсов)
        self.teacher = User.objects.create_user(
            username="test_teacher", password="password123", role="teacher"
        )
        # Создаем тестового студента
        self.student = User.objects.create_user(
            username="test_student", password="password123", role="student"
        )

        self.course_data = {
            "title": "Тестовый курс",
            "description": "Описание тестового курса",
        }
        # URL для создания/просмотра курсов (генерируется автоматически роутером)
        self.course_list_url = reverse("course-list")

    def test_create_course_unauthorized(self):
        """Неавторизованный пользователь не может создать курс (ожидаем 401)"""
        response = self.client.post(self.course_list_url, self.course_data)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_create_course_by_teacher(self):
        """Преподаватель может создать курс (ожидаем 201)"""
        self.client.force_authenticate(user=self.teacher)
        response = self.client.post(self.course_list_url, self.course_data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        # Проверяем, что владельцем автоматически стал преподаватель
        self.assertEqual(response.data["owner"], self.teacher.id)

    def test_create_course_by_student(self):
        """Студент не может создать курс (ожидаем 403 Forbidden)"""
        self.client.force_authenticate(user=self.student)
        response = self.client.post(self.course_list_url, self.course_data)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_read_courses_authorized(self):
        """Любой авторизованный пользователь может читать список курсов (200)"""
        self.client.force_authenticate(user=self.student)
        response = self.client.get(self.course_list_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
