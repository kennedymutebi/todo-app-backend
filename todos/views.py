from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework import status
from .models import Todo
from .serializers import TodoSerializer

class TodoViewSet(viewsets.ModelViewSet):
    """
    API endpoint for CRUD operations on todos
    GET /api/todos/ - List all todos
    POST /api/todos/ - Create new todo
    GET /api/todos/{id}/ - Get single todo
    PUT /api/todos/{id}/ - Update todo
    PATCH /api/todos/{id}/ - Partial update
    DELETE /api/todos/{id}/ - Delete todo
    """
    queryset = Todo.objects.all()
    serializer_class = TodoSerializer