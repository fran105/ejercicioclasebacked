from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from miApp.models import Tarea
from .serializador import TareaSerializer
from rest_framework.permissions import IsAuthenticated

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def listar_tareas(request):
    tareas = Tarea.objects.all()
    tareas_serializadas = TareaSerializer(tareas, many=True)
    return Response(tareas_serializadas.data)
