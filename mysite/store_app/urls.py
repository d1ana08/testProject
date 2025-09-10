from .views import CategoryViewSet, ProductViewSet
from django.urls import path, include
from rest_framework import routers

router = routers.SimpleRouter()
router.register(r'category', CategoryViewSet)
router.register(r'product', ProductViewSet)

urlpatterns = [
    path('', include(router.urls))
]