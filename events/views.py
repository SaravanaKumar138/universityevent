from django.shortcuts import render, get_object_or_404, redirect
from .models import Event, Registration
from django.contrib.auth.decorators import login_required

def event_list(request):
    events = Event.objects.all()
    return render(request, 'events/event_list.html', {'events': events})

@login_required
def event_create(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        date = request.POST.get('date')
        Event.objects.create(title=title, description=description, date=date, organizer=request.user)
        return redirect('event_list')
    return render(request, 'events/event_create.html')

@login_required
def event_register(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    Registration.objects.get_or_create(event=event, student=request.user)
    return redirect('event_list')
