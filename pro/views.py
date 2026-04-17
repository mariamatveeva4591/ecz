from urllib import request

from django.contrib.admin.utils import model_ngettext
from django.shortcuts import render, redirect, get_object_or_404
from .models import *

def main_view(request):
    employees = Employee.objects.all().select_related('position')

    search_emp = request.GET.get('search', '')
    if search_emp:
        employees = employees.filter(employee_fio__icontains=search_emp)

    filter_pos = request.GET.get('filter', '')
    if filter_pos:
        employees = employees.filter(position__title__icontains=int(filter_pos))
    return render(request, 'home.html', {
        'employees': employees,
        'search_emp': search_emp,
        'filter_pos': filter_pos,
    })

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username', '')
        password = request.POST.get('password', '')

        try:
            user = User.objects.get(login=username)

            if user.password == password:
                request.session['user.id']= user.id
                request.session['user.role'] = user.role.title
                request.session['user.role_id'] = user.role_id

                if user.role_id == 1:
                    return redirect('main_view')
                elif user.role_id == 2:
                    return redirect('men_view')
                else:
                    return redirect('login_view')
            else:
                return render(request, 'avt.html', {'error': 'Неверный логин'})
        except User.DoesNotExist:
            return render(request, 'avt.html',{'error':'Пользователь не найден'} )
    return render(request, 'avt.html')

def delete_epm(request, employee_id):
    employee = get_object_or_404(Employee, id=employee_id)
    employee.delete()
    return redirect('main_view')


def edit_emp(request, employee_id):
    employee = get_object_or_404(Employee, id=employee_id)
    company = Company.objects.all()
    position = Position.objects.all()

    if request.method == 'POST':
        employee.employee_fio = request.POST.get('employee_fio', '')
        employee.passport_series = request.POST.get('passport_series', '')
        employee.passport_number = request.POST.get('passport_number', '')
        employee.address = request.POST.get('address', '')
        employee.company_id = request.POST.get('company', '')
        employee.position_id = request.POST.get('position', '')
        employee.start_date = request.POST.get('start_date', '')
        employee.save()

        return redirect('main_view')
    return render(request, 'edit.html', {
        'employee': employee,
        'company': company,
        'position': position,
    })

def men_view(request):
    return render(request, 'men.html')
