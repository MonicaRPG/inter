from django.urls import path

from modules.information.adapters.input.controllers import LoginView, ReporteView

urlpatterns = [
    path("api/login/", LoginView.as_view(), name="login"),
    path("api/reporte/", ReporteView.as_view(), name="reporte"),
]
