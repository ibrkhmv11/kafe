from django.db import models

# Create your models here.

class order(models.Model):
    customer = models.ForeignKey('customers.Customer',on_delete=models.CASCADE)
    table_number = models.PositiveIntegerField()
    order_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=100)
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    payment_type = models.CharField(max_length=100)
    note = models.TextField(blank=True , null=True)
    is_paid = models.BooleanField(default=False)
    waiter_name = models.CharField(max_length=100)
    waiter_number = models.PositiveIntegerField()
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'{self.customer} >>>> {self.table_number}'

    class Meta:
        verbose_name = 'order'
        verbose_name_plural = 'orders'
        db_table = 'order'
        ordering = ['table_number']

class orderItem(models.Model):
    order = models.ForeignKey(order,on_delete=models.CASCADE)
    food = models.ForeignKey('menu.Food',on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    subtotal = models.DecimalField(max_digits=10, decimal_places=2)
    discount = models.DecimalField(max_digits=10, decimal_places=2)
    comment = models.TextField(blank=True)
    is_ready = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'{self.order} >>>> {self.food.name}'

    class Meta:
        verbose_name = 'orderItem'
        verbose_name_plural = 'orderItems'
        db_table = 'orderItem'
        ordering = ['order']
