from django.core.management.base import BaseCommand
from django.contrib.auth.models import User, Group
from core.models import Equipo, Repuesto, Ticket
from django.utils import timezone

class Command(BaseCommand):
    help = 'Crea grupos (Admin, Técnico, Bodeguero), usuarios demo y datos iniciales.'

    def handle(self, *args, **kwargs):
        for g in ['Admin','Técnico','Bodeguero']:
            Group.objects.get_or_create(name=g)
        self.stdout.write(self.style.SUCCESS('Grupos verificados'))

        # Usuarios demo
        users = [
            ('admin','Admin','admin123'),
            ('tecnico','Técnico','tecnico123'),
            ('bodeguero','Bodeguero','bodeguero123'),
        ]
        for username, gname, pwd in users:
            u, created = User.objects.get_or_create(username=username)
            if created:
                u.set_password(pwd)
                u.save()
            u.groups.clear()
            u.groups.add(Group.objects.get(name=gname))
        self.stdout.write(self.style.SUCCESS('Usuarios demo listos: admin/admin123, tecnico/tecnico123, bodeguero/bodeguero123'))

        # Datos ejemplo
        if not Equipo.objects.exists():
            e1 = Equipo.objects.create(codigo='EQ-001', nombre='PC Laboratorio 01', ubicacion='Lab A', responsable='Juan Perez')
            e2 = Equipo.objects.create(codigo='EQ-002', nombre='Impresora 3D', ubicacion='Lab B', responsable='Ana Diaz', estado='reparacion')
        if not Repuesto.objects.exists():
            r1 = Repuesto.objects.create(codigo='RP-001', nombre='Ventilador CPU', stock=5, minimo=2)
            r2 = Repuesto.objects.create(codigo='RP-002', nombre='SSD 480GB', stock=1, minimo=3)
        if not Ticket.objects.exists():
            Ticket.objects.create(codigo=f'TCK-{timezone.now().strftime("%y%m%d%H%M%S")}', equipo=Equipo.objects.first(), diagnostico='Ruidos anómalos', repuesto=None, cantidad=0, asignado_a='Técnico de turno', estado='abierto')
        self.stdout.write(self.style.SUCCESS('Datos de ejemplo creados.'))
