from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import transaction
from django.db.models import F, Q  
from .models import Equipo, Repuesto, Ticket
from .forms import EquipoForm, RepuestoForm, TicketForm
from .utils import in_group


@login_required
def home(request):
    # dashboard simple con KPIs
    kpis = {
        'equipos': Equipo.objects.count(),
        'reparacion': Equipo.objects.filter(estado='reparacion').count(),
        'bajo_stock': Repuesto.objects.filter(stock__lte=F('minimo')).count(),
        'tickets_abiertos': Ticket.objects.filter(estado='abierto').count(),
        'tickets_cerrados': Ticket.objects.filter(estado='cerrado').count(),
    }
    return render(request, 'core/home.html', {'kpis': kpis})

# Equipos (Admin/Técnico lectura; Admin CRUD)
@login_required
def equipos_list(request):
    q = request.GET.get('q', '')
    qs = Equipo.objects.all()
    if q:
        qs = qs.filter(
            Q(nombre__icontains=q) |
            Q(codigo__icontains=q) |
            Q(ubicacion__icontains=q) |
            Q(responsable__icontains=q)
        )
    return render(request, 'core/equipos_list.html', {'items': qs, 'q': q})

@in_group('Admin')
def equipos_new(request):
    form = EquipoForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Equipo creado')
        return redirect('equipos_list')
    return render(request, 'core/equipos_form.html', {'form': form, 'title':'Nuevo equipo'})

@in_group('Admin')
def equipos_edit(request, pk):
    obj = get_object_or_404(Equipo, pk=pk)
    form = EquipoForm(request.POST or None, instance=obj)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Equipo actualizado')
        return redirect('equipos_list')
    return render(request, 'core/equipos_form.html', {'form': form, 'title':'Editar equipo'})

# Inventario (Bodeguero CRUD; Admin lectura)
@login_required
def repuestos_list(request):
    q = request.GET.get('q', '')
    qs = Repuesto.objects.all()
    if q:
        qs = qs.filter(Q(nombre__icontains=q) | Q(codigo__icontains=q))
    return render(request, 'core/repuestos_list.html', {'items': qs, 'q': q})

@in_group('Bodeguero')
def repuestos_new(request):
    form = RepuestoForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Repuesto creado')
        return redirect('repuestos_list')
    return render(request, 'core/repuestos_form.html', {'form': form, 'title':'Nuevo repuesto'})

@in_group('Bodeguero')
def repuestos_edit(request, pk):
    obj = get_object_or_404(Repuesto, pk=pk)
    form = RepuestoForm(request.POST or None, instance=obj)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Repuesto actualizado')
        return redirect('repuestos_list')
    return render(request, 'core/repuestos_form.html', {'form': form, 'title':'Editar repuesto'})

# Tickets (Técnico crea/cierra; Admin lectura)
@login_required
def tickets_list(request):
    q = request.GET.get('q', '')
    qs = Ticket.objects.select_related('equipo', 'repuesto').all()
    if q:
        qs = qs.filter(
            Q(codigo__icontains=q) |
            Q(diagnostico__icontains=q) |
            Q(asignado_a__icontains=q)
        )
    return render(request, 'core/tickets_list.html', {'items': qs, 'q': q})

@in_group('Técnico')
@transaction.atomic
def tickets_new(request):
    form = TicketForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        ticket = form.save(commit=False)
        # generar código simple
        from django.utils import timezone
        ticket.codigo = f"TCK-{timezone.now().strftime('%y%m%d%H%M%S')}"
        ticket.save()
        messages.success(request, 'Ticket creado')
        return redirect('tickets_list')
    return render(request, 'core/tickets_form.html', {'form': form, 'title':'Nuevo ticket'})

@in_group('Técnico')
@transaction.atomic
def tickets_close(request, pk):
    t = get_object_or_404(Ticket, pk=pk)
    if t.estado == 'cerrado':
        messages.info(request, 'El ticket ya está cerrado')
        return redirect('tickets_list')
    # descontar repuesto si aplica
    if t.repuesto and t.cantidad:
        rep = t.repuesto
        rep.stock = max(0, rep.stock - t.cantidad)
        rep.save()
    t.estado = 'cerrado'
    t.save()
    messages.success(request, 'Ticket cerrado')
    return redirect('tickets_list')
