from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Owner, Location

@login_required
def owner_list(request):
    search_query = request.GET.get('search', '')
    
    owners = Owner.objects.all()
    
    if search_query:
        owners = owners.filter(
            Q(first_name__icontains=search_query) |
            Q(last_name__icontains=search_query) |
            Q(email__icontains=search_query) |
            Q(phone__icontains=search_query)
        )
    
    owners = owners.order_by('last_name', 'first_name')
    
    context = {
        'owners': owners,
        'search_query': search_query,
    }
    return render(request, 'owners/owner_list.html', context)

@login_required
def owner_detail(request, pk):
    owner = get_object_or_404(Owner, pk=pk)
    livestock = owner.livestock_owned.all().order_by('-created_at')
    
    context = {
        'owner': owner,
        'livestock': livestock,
    }
    return render(request, 'owners/owner_detail.html', context)

@login_required
def owner_create(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        phone = request.POST.get('phone', '')
        address = request.POST.get('address', '')
        city = request.POST.get('city', '')
        state = request.POST.get('state', '')
        zip_code = request.POST.get('zip_code', '')
        country = request.POST.get('country', 'USA')
        notes = request.POST.get('notes', '')
        
        try:
            owner = Owner.objects.create(
                first_name=first_name,
                last_name=last_name,
                email=email,
                phone=phone,
                address=address,
                city=city,
                state=state,
                zip_code=zip_code,
                country=country,
                notes=notes
            )
            messages.success(request, f'Owner {owner.full_name} created successfully!')
            return redirect('owner_detail', pk=owner.pk)
        except Exception as e:
            messages.error(request, f'Error creating owner: {str(e)}')
    
    return render(request, 'owners/owner_form.html', {})

@login_required
def owner_edit(request, pk):
    owner = get_object_or_404(Owner, pk=pk)
    
    if request.method == 'POST':
        owner.first_name = request.POST.get('first_name')
        owner.last_name = request.POST.get('last_name')
        owner.email = request.POST.get('email')
        owner.phone = request.POST.get('phone', '')
        owner.address = request.POST.get('address', '')
        owner.city = request.POST.get('city', '')
        owner.state = request.POST.get('state', '')
        owner.zip_code = request.POST.get('zip_code', '')
        owner.country = request.POST.get('country', 'USA')
        owner.notes = request.POST.get('notes', '')
        
        try:
            owner.save()
            messages.success(request, f'Owner {owner.full_name} updated successfully!')
            return redirect('owner_detail', pk=owner.pk)
        except Exception as e:
            messages.error(request, f'Error updating owner: {str(e)}')
    
    context = {
        'owner': owner,
        'is_edit': True,
    }
    return render(request, 'owners/owner_form.html', context)
