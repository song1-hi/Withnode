from django.shortcuts import render, redirect
from .forms import CrewApplicationForm

def crew_apply(request):
    if request.method == 'POST':
        form = CrewApplicationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('crew_done')
    else:
        form = CrewApplicationForm()
    return render(request, 'crew/crew_apply.html', {'form':form})

def crew_done(request):
    return render(request, 'crew/crew_done.html')