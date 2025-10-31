from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import HealthRecord, Vaccination, WeightRecord
from livestock.models import Livestock

@login_required
def health_records(request):
    livestock_id = request.GET.get('livestock')
    record_type = request.GET.get('type')
    
    records = HealthRecord.objects.all()
    
    if livestock_id:
        records = records.filter(livestock_id=livestock_id)
    
    if record_type:
        records = records.filter(record_type=record_type)
    
    records = records.order_by('-date')
    all_livestock = Livestock.objects.filter(status='alive').order_by('tag_number')
    
    context = {
        'records': records,
        'record_types': HealthRecord.RECORD_TYPES,
        'selected_type': record_type,
        'all_livestock': all_livestock,
    }
    return render(request, 'health/health_records.html', context)

@login_required
def health_record_create(request, livestock_pk):
    livestock = get_object_or_404(Livestock, pk=livestock_pk)
    
    if request.method == 'POST':
        try:
            HealthRecord.objects.create(
                livestock=livestock,
                record_type=request.POST.get('record_type'),
                date=request.POST.get('date'),
                veterinarian=request.POST.get('veterinarian', ''),
                diagnosis=request.POST.get('diagnosis', ''),
                treatment=request.POST.get('treatment', ''),
                medications=request.POST.get('medications', ''),
                cost=request.POST.get('cost') or None,
                next_checkup_date=request.POST.get('next_checkup_date') or None,
                notes=request.POST.get('notes', '')
            )
            messages.success(request, 'Health record created successfully!')
            return redirect('livestock_detail', pk=livestock_pk)
        except Exception as e:
            messages.error(request, f'Error creating health record: {str(e)}')
    
    context = {
        'livestock': livestock,
        'record_types': HealthRecord.RECORD_TYPES,
    }
    return render(request, 'health/health_record_form.html', context)

@login_required
def vaccination_create(request, livestock_pk):
    livestock = get_object_or_404(Livestock, pk=livestock_pk)
    
    if request.method == 'POST':
        try:
            Vaccination.objects.create(
                livestock=livestock,
                vaccine_name=request.POST.get('vaccine_name'),
                date_administered=request.POST.get('date_administered'),
                next_due_date=request.POST.get('next_due_date') or None,
                batch_number=request.POST.get('batch_number', ''),
                veterinarian=request.POST.get('veterinarian', ''),
                notes=request.POST.get('notes', '')
            )
            messages.success(request, 'Vaccination record created successfully!')
            return redirect('livestock_detail', pk=livestock_pk)
        except Exception as e:
            messages.error(request, f'Error creating vaccination: {str(e)}')
    
    context = {'livestock': livestock}
    return render(request, 'health/vaccination_form.html', context)

@login_required
def weight_record_create(request, livestock_pk):
    livestock = get_object_or_404(Livestock, pk=livestock_pk)
    
    if request.method == 'POST':
        try:
            WeightRecord.objects.create(
                livestock=livestock,
                date=request.POST.get('date'),
                weight=request.POST.get('weight'),
                notes=request.POST.get('notes', '')
            )
            messages.success(request, 'Weight record created successfully!')
            return redirect('livestock_detail', pk=livestock_pk)
        except Exception as e:
            messages.error(request, f'Error creating weight record: {str(e)}')
    
    context = {'livestock': livestock}
    return render(request, 'health/weight_record_form.html', context)
