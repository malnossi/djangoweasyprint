from django.db import models


class Invoice(models.Model):
    number = models.CharField(max_length=20, unique=True)
    date = models.DateField(auto_now_add=True)
    client_name = models.CharField(max_length=200)
    client_address = models.TextField()
    total = models.DecimalField(max_digits=10, decimal_places=2)
    # … other fields: VAT, terms, etc.

    def __str__(self):
        return f"Invoice {self.number} - {self.client_name}"


class InvoiceItem(models.Model):
    invoice = models.ForeignKey(Invoice, on_delete=models.CASCADE, related_name="items")
    description = models.CharField(max_length=255)
    quantity = models.IntegerField(default=1)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)

    @property
    def line_total(self):
        return self.quantity * self.unit_price

    def __str__(self):
        return f"{self.description} ({self.quantity} × {self.unit_price})"
