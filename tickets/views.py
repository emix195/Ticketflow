from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import get_object_or_404, redirect, render

from .forms import TicketForm, TicketStatusForm
from .models import Ticket


def staff_required(view_func):
    decorated = login_required(user_passes_test(lambda u: u.is_staff, login_url='/login/')(view_func))
    return decorated


def create_ticket(request):
    if request.method == 'POST':
        form = TicketForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Zgłoszenie zostało wysłane.')
            return redirect('create_ticket')
    else:
        form = TicketForm()

    return render(request, 'tickets/create_ticket.html', {'form': form})


@staff_required
def ticket_list(request):
    tickets = Ticket.objects.all()

    status = request.GET.get('status')
    category = request.GET.get('category')
    priority = request.GET.get('priority')

    if status:
        tickets = tickets.filter(status=status)
    if category:
        tickets = tickets.filter(category=category)
    if priority:
        tickets = tickets.filter(priority=priority)

    context = {
        'tickets': tickets,
        'status_choices': Ticket.STATUS_CHOICES,
        'category_choices': Ticket.CATEGORY_CHOICES,
        'priority_choices': Ticket.PRIORITY_CHOICES,
        'selected_status': status,
        'selected_category': category,
        'selected_priority': priority,
    }
    return render(request, 'tickets/ticket_list.html', context)


@staff_required
def ticket_detail(request, ticket_id):
    ticket = get_object_or_404(Ticket, id=ticket_id)

    if request.method == 'POST':
        form = TicketStatusForm(request.POST, instance=ticket)
        if form.is_valid():
            form.save()
            messages.success(request, 'Zgłoszenie zostało zaktualizowane.')
            return redirect('ticket_detail', ticket_id=ticket.id)
    else:
        form = TicketStatusForm(instance=ticket)

    return render(request, 'tickets/ticket_detail.html', {
        'ticket': ticket,
        'form': form,
    })