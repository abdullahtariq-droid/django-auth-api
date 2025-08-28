from django.db import models

# Create your models here.


class Transaction(models.Model):
    class TransactionType(models.TextChoices):
        CREDIT = 'credit', 'Credit'
        DEBIT = 'debit', 'Debit'
    title = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    transaction_type = models.CharField(
        max_length=10,
        choices=TransactionType.choices
    )

    def save(self, *args, **kwargs):
        if self.transaction_type == self.TransactionType.DEBIT:
            self.amount = self.amount * -1
        return super().save(*args, **kwargs)
