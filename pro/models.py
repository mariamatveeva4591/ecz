from django.db import models

class Role(models.Model):
    title = models.CharField()

class User(models.Model):
    role = models.ForeignKey(Role, on_delete=models.CASCADE)
    login = models.CharField()
    password = models.IntegerField() #из за того что тип Integer а не Char авторизация не работает

class Company(models.Model):
    name = models.CharField()
    inn = models.IntegerField()
    legal_address = models.CharField()
    phone = models.CharField()

class Position(models.Model):
    title = models.CharField()

class Employee(models.Model):
    employee_fio = models.CharField()
    passport_series = models.IntegerField()
    passport_number = models.IntegerField()
    address = models.CharField()
    company = models.ForeignKey(Company, on_delete=models.CASCADE)
    position = models.ForeignKey(Position, on_delete=models.CASCADE)
    start_date = models.DateField()

