from django.urls import path
from .views import EstadoFinancieroListCreateAPIView, EstadoFinancieroTransicionAPIView

urlpatterns = [
    path("", EstadoFinancieroListCreateAPIView.as_view(), name="eeff-list-create"),
    path(
        "<int:eeff_id>/validar/",
        EstadoFinancieroTransicionAPIView.as_view(estado_destino="VALIDADO"),
        name="eeff-validar",
    ),
    path(
        "<int:eeff_id>/aprobar/",
        EstadoFinancieroTransicionAPIView.as_view(estado_destino="APROBADO"),
        name="eeff-aprobar",
    ),
]
