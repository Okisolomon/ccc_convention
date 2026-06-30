from django.urls import path
from . import views

urlpatterns = [
    path("", views.register, name="register"),
    path("payment/<int:attendee_id>/", views.payment, name="payment"),
    path("status/", views.check_status, name="check_status"),
    path("dashboard/", views.dashboard, name="dashboard"),
]