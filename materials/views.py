from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Course, Material
from .serializers import CourseSerializer, MaterialSerializer
from .permissions import IsOwnerOrAdminOrReadOnly


class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrAdminOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class MaterialViewSet(viewsets.ModelViewSet):
    queryset = Material.objects.all()
    serializer_class = MaterialSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrAdminOrReadOnly]

    # 🔥 Отдельный эндпоинт для проверки тестов (Требование ТЗ)
    @action(detail=True, methods=['post'], url_path='check')
    def check_answers(self, request, pk=None):
        material = self.get_object()
        user_answers = request.data.get("answers", {})

        correct_count = 0
        total_questions = material.questions.count()

        for q_id, a_id in user_answers.items():
            try:
                answer = material.questions.get(id=q_id).answers.get(id=a_id)
                if answer.is_correct:
                    correct_count += 1
            except:
                pass

        score = (correct_count / total_questions * 100) if total_questions > 0 else 0

        return Response({
            "total": total_questions,
            "correct": correct_count,
            "score": f"{score:.1f}%"
        })
