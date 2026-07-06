from django.db import models

# Create your models here.

class Customer(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    phone_number = models.IntegerField()
    address = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    birth_date = models.DateField()
    is_active = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.first_name} >>>> {self.last_name}"

    class Meta:
        db_table = 'customer'
        verbose_name = 'customer'
        verbose_name_plural = 'customers'
        ordering = ['first_name', 'last_name']

class Reservation(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    table_number = models.IntegerField()
    people_count = models.IntegerField()
    status = models.BooleanField(default=False)
    note = models.TextField(blank=True , null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.customer} >>>> {self.table_number}"

    class Meta:
        db_table = 'reservation'
        verbose_name = 'reservation'
        verbose_name_plural = 'reservations'
        ordering = ['table_number']




