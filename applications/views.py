from django.shortcuts import render, redirect

def dashboard(request):
    return render(request, 'dashboard.html')

def apply(request):
    if request.method == 'POST':
        return redirect('dashboard')
    return render(request, 'apply.html')