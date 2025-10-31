from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q, Count
from .models import Livestock, OwnershipRecord, FeedSchedule
from owners.models import Owner, Location
from health.models import HealthRecord, Vaccination, WeightRecord
from breeding.models import BreedingRecord
from datetime import date

@login_required
def dashboard(request):
    total_livestock = Livestock.objects.filter(status='alive').count()
    total_owners = Owner.objects.filter(is_active=True).count()
    total_locations = Location.objects.filter(is_active=True).count()
    
    livestock_by_type = Livestock.objects.filter(status='alive').values('animal_type').annotate(count=Count('id'))
    recent_livestock = Livestock.objects.all().order_by('-created_at')[:5]
    recent_health_records = HealthRecord.objects.all().order_by('-date')[:5]
    upcoming_vaccinations = Vaccination.objects.filter(next_due_date__gte=date.today()).order_by('next_due_date')[:5]
    
    context = {
        'total_livestock': total_livestock,
        'total_owners': total_owners,
        'total_locations': total_locations,
        'livestock_by_type': livestock_by_type,
        'recent_livestock': recent_livestock,
        'recent_health_records': recent_health_records,
        'upcoming_vaccinations': upcoming_vaccinations,
    }
    return render(request, 'dashboard.html', context)

@login_required
def livestock_list(request):
    search_query = request.GET.get('search', '')
    animal_type = request.GET.get('type', '')
    status = request.GET.get('status', '')
    
    livestock = Livestock.objects.all()
    
    if search_query:
        livestock = livestock.filter(
            Q(tag_number__icontains=search_query) |
            Q(name__icontains=search_query) |
            Q(breed__icontains=search_query)
        )
    
    if animal_type:
        livestock = livestock.filter(animal_type=animal_type)
    
    if status:
        livestock = livestock.filter(status=status)
    
    livestock = livestock.order_by('-created_at')
    
    context = {
        'livestock': livestock,
        'search_query': search_query,
        'animal_types': Livestock.ANIMAL_TYPES,
        'status_choices': Livestock.STATUS_CHOICES,
        'selected_type': animal_type,
        'selected_status': status,
    }
    return render(request, 'livestock/livestock_list.html', context)

@login_required
def livestock_detail(request, pk):
    livestock = get_object_or_404(Livestock, pk=pk)
    health_records = livestock.health_records.all().order_by('-date')[:10]
    vaccinations = livestock.vaccinations.all().order_by('-date_administered')[:10]
    weight_records = livestock.weight_records.all().order_by('-date')[:10]
    ownership_history = livestock.ownership_history.all().order_by('-start_date')
    
    context = {
        'livestock': livestock,
        'health_records': health_records,
        'vaccinations': vaccinations,
        'weight_records': weight_records,
        'ownership_history': ownership_history,
    }
    return render(request, 'livestock/livestock_detail.html', context)

@login_required
def livestock_create(request):
    if request.method == 'POST':
        tag_number = request.POST.get('tag_number')
        name = request.POST.get('name', '')
        animal_type = request.POST.get('animal_type')
        breed = request.POST.get('breed', '')
        gender = request.POST.get('gender')
        date_of_birth = request.POST.get('date_of_birth')
        color = request.POST.get('color', '')
        weight = request.POST.get('weight') or None
        current_owner_id = request.POST.get('current_owner')
        location_id = request.POST.get('location') or None
        status = request.POST.get('status', 'alive')
        notes = request.POST.get('notes', '')
        
        try:
            livestock = Livestock.objects.create(
                tag_number=tag_number,
                name=name,
                animal_type=animal_type,
                breed=breed,
                gender=gender,
                date_of_birth=date_of_birth,
                color=color,
                weight=weight,
                current_owner_id=current_owner_id,
                location_id=location_id,
                status=status,
                notes=notes
            )
            messages.success(request, f'Livestock {livestock.tag_number} created successfully!')
            return redirect('livestock_detail', pk=livestock.pk)
        except Exception as e:
            messages.error(request, f'Error creating livestock: {str(e)}')
    
    owners = Owner.objects.filter(is_active=True)
    locations = Location.objects.filter(is_active=True)
    
    context = {
        'owners': owners,
        'locations': locations,
        'animal_types': Livestock.ANIMAL_TYPES,
        'gender_choices': Livestock.GENDER_CHOICES,
        'status_choices': Livestock.STATUS_CHOICES,
    }
    return render(request, 'livestock/livestock_form.html', context)

@login_required
def livestock_edit(request, pk):
    livestock = get_object_or_404(Livestock, pk=pk)
    
    if request.method == 'POST':
        livestock.tag_number = request.POST.get('tag_number')
        livestock.name = request.POST.get('name', '')
        livestock.animal_type = request.POST.get('animal_type')
        livestock.breed = request.POST.get('breed', '')
        livestock.gender = request.POST.get('gender')
        livestock.date_of_birth = request.POST.get('date_of_birth')
        livestock.color = request.POST.get('color', '')
        livestock.weight = request.POST.get('weight') or None
        livestock.current_owner_id = request.POST.get('current_owner')
        livestock.location_id = request.POST.get('location') or None
        livestock.status = request.POST.get('status')
        livestock.notes = request.POST.get('notes', '')
        
        try:
            livestock.save()
            messages.success(request, f'Livestock {livestock.tag_number} updated successfully!')
            return redirect('livestock_detail', pk=livestock.pk)
        except Exception as e:
            messages.error(request, f'Error updating livestock: {str(e)}')
    
    owners = Owner.objects.filter(is_active=True)
    locations = Location.objects.filter(is_active=True)
    
    context = {
        'livestock': livestock,
        'owners': owners,
        'locations': locations,
        'animal_types': Livestock.ANIMAL_TYPES,
        'gender_choices': Livestock.GENDER_CHOICES,
        'status_choices': Livestock.STATUS_CHOICES,
        'is_edit': True,
    }
    return render(request, 'livestock/livestock_form.html', context)

@login_required
def livestock_delete(request, pk):
    livestock = get_object_or_404(Livestock, pk=pk)
    if request.method == 'POST':
        tag_number = livestock.tag_number
        livestock.delete()
        messages.success(request, f'Livestock {tag_number} deleted successfully!')
        return redirect('livestock_list')
    
    context = {'livestock': livestock}
    return render(request, 'livestock/livestock_confirm_delete.html', context)
