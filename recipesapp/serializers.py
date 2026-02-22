from rest_framework import serializers

from recipesapp.models import Recipe

class RecipeSerializer(serializers.ModelSerializer):
    class Meta:
        model  = Recipe
        fields = ['id', 'name', 'description', 'ingredients', 'time', 'servings', 'difficulty', 'created_at']
        read_only_fields = ['id', 'created_at']