from django.urls import path
from .views import ActasView, CrearGestionView, CustomTokenObtainPairView, ActasView, ActaDetalleView, CrearGestionView


urlpatterns = [
    path('login/', CustomTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('actas/', ActasView.as_view(), name='actas'),
    path('actas/<int:id>/', ActaDetalleView.as_view(), name='acta_detalle'),
    path('gestiones/', CrearGestionView.as_view(), name='crear-gestion'),
] 