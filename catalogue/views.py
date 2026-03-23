from urllib.parse import urlencode

from django.db.models import F, Q
from django.shortcuts import redirect, render
from django.urls import reverse

from .forms import ProductRequestForm
from .models import NutzenOption, NutzungsberechtigtOption, ProductRequest, Software


def software_list(request):
    queryset = Software.objects.all()

    q = request.GET.get('q', '').strip()
    nutzen_filter = request.GET.get('nutzen', '')
    berechtigt_filter = request.GET.get('nutzungsberechtigt', '')

    if q:
        queryset = queryset.filter(
            Q(name__icontains=q)
            | Q(hersteller__icontains=q)
            | Q(beschreibung__icontains=q)
            | Q(support__icontains=q)
        )

    if nutzen_filter:
        queryset = queryset.filter(nutzen__key=nutzen_filter)

    if berechtigt_filter:
        queryset = queryset.filter(nutzungsberechtigt__key=berechtigt_filter)

    # Build "remove single filter" URLs for the active-filter chips
    base = reverse('software_list')
    all_params = {}
    if q:
        all_params['q'] = q
    if nutzen_filter:
        all_params['nutzen'] = nutzen_filter
    if berechtigt_filter:
        all_params['nutzungsberechtigt'] = berechtigt_filter

    def make_url(exclude_key):
        params = {k: v for k, v in all_params.items() if k != exclude_key}
        return (base + '?' + urlencode(params)) if params else base

    nutzen_label = (
        NutzenOption.objects.filter(key=nutzen_filter).values_list('label', flat=True).first()
        or nutzen_filter
    )
    berechtigt_label = (
        NutzungsberechtigtOption.objects.filter(key=berechtigt_filter).values_list('label', flat=True).first()
        or berechtigt_filter
    )

    context = {
        'software_list': queryset,
        'q': q,
        'nutzen_filter': nutzen_filter,
        'berechtigt_filter': berechtigt_filter,
        'nutzen_choices': list(NutzenOption.objects.values_list('key', 'label')),
        'berechtigt_choices': list(NutzungsberechtigtOption.objects.values_list('key', 'label')),
        'total_count': queryset.count(),
        'clear_q_url': make_url('q'),
        'clear_nutzen_url': make_url('nutzen'),
        'clear_berechtigt_url': make_url('nutzungsberechtigt'),
        'nutzen_label': nutzen_label,
        'berechtigt_label': berechtigt_label,
    }
    return render(request, 'catalogue/software_list.html', context)


def request_product(request):
    if request.method == 'POST':
        form = ProductRequestForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name'].strip()
            try:
                obj = ProductRequest.objects.get(name__iexact=name)
                ProductRequest.objects.filter(pk=obj.pk).update(
                    anzahl=F('anzahl') + 1
                )
            except ProductRequest.DoesNotExist:
                ProductRequest.objects.create(name=name)
            return redirect('request_success')
    else:
        form = ProductRequestForm()

    return render(request, 'catalogue/request_product.html', {'form': form})


def request_success(request):
    return render(request, 'catalogue/request_success.html')
