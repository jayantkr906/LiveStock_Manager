from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import BreedingRecord, Offspring
from livestock.models import Livestock

@login_required
def breeding_records(request):
    status = request.GET.get('status')
    
    records = BreedingRecord.objects.all()
    
    if status:
        records = records.filter(status=status)
    
    records = records.order_by('-breeding_date')
    
    context = {
        'records': records,
        'status_choices': BreedingRecord.STATUS_CHOICES,
        'selected_status': status,
    }
    return render(request, 'breeding/breeding_records.html', context)

@login_required
def breeding_record_create(request):
    if request.method == 'POST':
        try:
            BreedingRecord.objects.create(
                mother_id=request.POST.get('mother'),
                father_id=request.POST.get('father'),
                breeding_date=request.POST.get('breeding_date'),
                expected_due_date=request.POST.get('expected_due_date') or None,
                actual_birth_date=request.POST.get('actual_birth_date') or None,
                status=request.POST.get('status', 'planned'),
                number_of_offspring=request.POST.get('number_of_offspring', 0),
                notes=request.POST.get('notes', '')
            )
            messages.success(request, 'Breeding record created successfully!')
            return redirect('breeding_records')
        except Exception as e:
            messages.error(request, f'Error creating breeding record: {str(e)}')
    
    livestock = Livestock.objects.filter(status='alive').order_by('tag_number')
    context = {
        'livestock': livestock,
        'status_choices': BreedingRecord.STATUS_CHOICES,
    }
    return render(request, 'breeding/breeding_record_form.html', context)

@login_required
def breeding_record_detail(request, pk):
    record = get_object_or_404(BreedingRecord, pk=pk)
    offspring = record.offspring.all()
    
    context = {
        'record': record,
        'offspring': offspring,
    }
    return render(request, 'breeding/breeding_record_detail.html', context)
