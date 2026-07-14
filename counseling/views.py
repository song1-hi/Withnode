from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Expert
from .forms import ReservationForm

def expert_list(request):
    experts = Expert.objects.all()
    return render(request, 'counseling/expert_list.html', {'experts': experts})

@login_required
def reservation_create(request):
    if request.method == 'POST':
        form = ReservationForm(request.POST)
        if form.is_valid():
            reservation = form.save(commit=False)
            reservation.applicant = request.user
            reservation.save()
            return redirect('reservation_done')
    else:
        form = ReservationForm()
    return render(request, 'counseling/reservation_form.html', {'form': form})

def reservation_done(request):
    return render(request, 'counseling/reservation_done.html')