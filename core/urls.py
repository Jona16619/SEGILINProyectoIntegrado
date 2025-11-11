from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('equipos/', views.equipos_list, name='equipos_list'),
    path('equipos/nuevo/', views.equipos_new, name='equipos_new'),
    path('equipos/<int:pk>/editar/', views.equipos_edit, name='equipos_edit'),

    path('repuestos/', views.repuestos_list, name='repuestos_list'),
    path('repuestos/nuevo/', views.repuestos_new, name='repuestos_new'),
    path('repuestos/<int:pk>/editar/', views.repuestos_edit, name='repuestos_edit'),

    path('tickets/', views.tickets_list, name='tickets_list'),
    path('tickets/nuevo/', views.tickets_new, name='tickets_new'),
    path('tickets/<int:pk>/cerrar/', views.tickets_close, name='tickets_close'),
]
