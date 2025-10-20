from rest_framework.routers import DefaultRouter
from .views import AutorViewSet, LibrosViewSet

router = DefaultRouter()
router.register(r'autor', AutorViewSet)
router.register(r'libros', LibrosViewSet)

urlpatterns = router.urls