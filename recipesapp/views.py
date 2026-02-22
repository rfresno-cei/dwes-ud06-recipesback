from recipesapp.models import Recipe

from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated

from recipesapp.serializers import RecipeSerializer

# Create your views here.
class RecipeViewSet(ModelViewSet):
    queryset = Recipe.objects.all()
    serializer_class   = RecipeSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        # Cada usuario solo ve sus propias recetas
        return Recipe.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        # Asigna automáticamente el usuario autenticado al crear
        serializer.save(user=self.request.user)