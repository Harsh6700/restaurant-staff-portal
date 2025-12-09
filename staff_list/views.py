from django.shortcuts import render, get_object_or_404
from django.db.models import Q

from .models import Staff


def home(request):
    return render(request, 'staff_list/home.html')


def staff_list(request):
    staff_qs = Staff.objects.all()

    query = request.GET.get("q", "").strip()
    if query:
        staff_qs = staff_qs.filter(
            Q(name__icontains=query) |
            Q(role__icontains=query) |
            Q(section__name__icontains=query)
        )

    context = {
        "staff": staff_qs,
        "query": query,
    }
    return render(request, 'staff_list/staff_list.html', context)


def staff_detail(request, slug):
    staff = get_object_or_404(Staff, slug=slug)
    shifts = staff.shift_set.order_by("date", "start_time")

    context = {
        "member": staff,
        "shifts": shifts,
    }
    return render(request, 'staff_list/staff_detail.html', context)
