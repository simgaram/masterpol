from django.shortcuts import render, redirect, get_object_or_404
from .models import PartnerContact, PartnerType, Organization, Sale, Product
from django.http import HttpResponse


def partners(request):
    partners = PartnerContact.objects.all()
    return render(request, 'partners.html', {'partners': partners})


def edit_partner(request, partner_id):
    partner = get_object_or_404(PartnerContact, id=partner_id)

    if request.method == 'POST':
        partner.fio = request.POST.get('fio')
        partner.phone = request.POST.get('phone')
        partner.email = request.POST.get('email')
        partner.address = request.POST.get('address')

        # Обновляем организацию
        org_name = request.POST.get('organization')
        organization, created = Organization.objects.get_or_create(name=org_name)
        partner.organization = organization

        # Обновляем тип партнера
        type_name = request.POST.get('partner_type')
        partner_type, created = PartnerType.objects.get_or_create(name=type_name)
        partner.partner_type = partner_type

        partner.rating = int(request.POST.get('rating', 10))
        partner.save()
        return redirect('partners')

    return render(request, 'edit_partner.html', {'partner': partner})


def add_partner(request):
    if request.method == 'POST':
        # Создаем организацию
        org_name = request.POST.get('organization')
        organization, created = Organization.objects.get_or_create(name=org_name)

        # Создаем тип партнера
        type_name = request.POST.get('partner_type')
        partner_type, created = PartnerType.objects.get_or_create(name=type_name)

        # Создаем партнера
        partner = PartnerContact.objects.create(
            organization=organization,
            partner_type=partner_type,
            fio=request.POST.get('fio'),
            phone=request.POST.get('phone'),
            email=request.POST.get('email'),
            address=request.POST.get('address'),
            rating=int(request.POST.get('rating', 10))
        )

        return redirect('partners')

    return render(request, 'add_partner.html')


def sales_history(request):
    sales = Sale.objects.all().select_related('product', 'partner_name')
    return render(request, 'sales_history.html', {'sales': sales})