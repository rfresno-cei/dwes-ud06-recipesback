from django.urls import include, path

from recipesapp import views

from rest_framework.routers import DefaultRouter

router = DefaultRouter(trailing_slash=False)
router.register("recipes", views.RecipeViewSet)

urlpatterns = [
    path('api/', include(router.urls))
]