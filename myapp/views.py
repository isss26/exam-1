from django.shortcuts import render, redirect, get_object_or_404
from .models import Category, Ticket

# Create your views here.

def home(request):
    category = Category.objects.all()
    ticket = Ticket.objects.all()
    return render(request, 'home.html', {'category': category, 'ticket': ticket})

def create_category(request):
    if request.method == 'POST':
        Category.objects.create(
            name = request.POST['name'],
            description = request.POST['description']
        )
        return redirect('home')
    return render(request, 'create_category.html')

def update_category(request, pk):
    category = get_object_or_404(Category, pk = pk)
    if request.method == 'POST':
        category.name = request.POST['name']
        category.description = request.POST['description']
        category.save()
        return redirect('home')
    return render(request, 'update_category.html', {'category': category})

def delete_category(request, pk):
    category = get_object_or_404(Category, pk = pk)
    if request.method == 'POST':
        category.delete()
        return redirect('home')
    return render(request, 'delete_category.html', {'category': category})

def create_ticket(request):
    category = Category.objects.all()
    if request.method == 'POST':
        Ticket.objects.create(
            title = request.POST['title'],
            description = request.POST['description'],
            status = request.POST['status'],
            priority = request.POST['priority'],
            category = Category.objects.get(id=request.POST['category'])
        )
        return redirect('home')
    return render(request, 'create_ticket.html', {'category': category})

def uptade_ticket(request, pk):
    category = Category.objects.all()
    ticket = get_object_or_404(Ticket, pk = pk)
    
    if request.method == 'POST':
        ticket.title = request.POST['title']
        ticket.description = request.POST['description']
        ticket.status = request.POST['status'],
        ticket.priority = request.POST['priority'],
        ticket.category = Category.objects.get(id=request.POST['category'])
        ticket.save()
        
        return redirect('home')
    return render(request, 'uptade_ticket.html', {'category': category, 'ticket': ticket})


def delete_ticker(request, pk):
    ticket = get_object_or_404(Ticket, pk = pk)
    if request.method == 'POST':
        ticket.delete()
        return redirect('home')
    return render(request, 'delete_ticket.html', {'ticket': ticket})