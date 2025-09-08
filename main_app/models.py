from django.contrib.auth.models import AbstractUser
from django.db import models
from django.core.validators import MinValueValidator, MaxLengthValidator
from django.forms import ValidationError


class User(AbstractUser):
    class Role(models.TextChoices):
        ADMIN = "admin", "Admin"
        VENDOR = "seller", "Seller"
        CUSTOMER = "customer", "Customer"

    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.CUSTOMER
    )

    class Meta:
        db_table = 'users'




class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta: abstract = True


class Category(models.Model):
    name = models.CharField(max_length=200, unique=True)
    is_active = models.BooleanField(default=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    class Meta:
        ordering = ["name"]
        db_table = 'categories'
    def __str__(self):
        return self.name



class Product(TimeStampedModel):
    name = models.CharField(max_length=200, unique=True)
    price_in_cents = models.IntegerField()
    in_stock = models.BooleanField(default=True)
    created_date = models.DateField(null=True)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    tags = models.ManyToManyField("Tag", related_name="products", blank=True)

    def clean(self):
        # cross-field model validation (called by ModelForm full_clean)
        if self.name == "not du" and self.price_in_cents is not None and self.price_in_cents < 100:
            raise ValidationError({"name": "Invalid combo with price < 100"})


    @property
    def price(self):
        """Return price in whole units (e.g., 12.99)."""
        return self.price_cents / 100

    @property
    def formatted_price(self):
        """Return price with currency."""
        return f"{self.price:.2f} {self.currency}"


    class Meta:

        db_table = 'products'



class Attribute(models.Model):
    name = models.CharField(max_length=100, unique=True)

class AttributeValue(models.Model):
    attribute = models.ForeignKey(Attribute, on_delete=models.CASCADE, related_name="values")
    value = models.CharField(max_length=100)
    class Meta:
        unique_together = [("attribute", "value")]

class ProductVariant(TimeStampedModel):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="variants")
    sku = models.CharField(max_length=64, unique=True, db_index=True)
    price_cents = models.IntegerField(null=True, blank=True)  # optional override
    stock_qty = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)

class VariantAttributeValue(models.Model):
    variant = models.ForeignKey(ProductVariant, on_delete=models.CASCADE, related_name="attributes")
    attribute = models.ForeignKey(Attribute, on_delete=models.CASCADE)
    value = models.ForeignKey(AttributeValue, on_delete=models.CASCADE)
    class Meta:
        unique_together = [("variant", "attribute")]



class Tag(models.Model):
    name = models.CharField(max_length=60, unique=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name

