
from rest_framework import serializers
from django.db import transaction
from .models import Invoice , InvoiceItem


class InvoiceItemSerializer(serializers.ModelSerializer):
    subtotal = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)
    product_name = serializers.CharField(source='product.name', read_only=True)

    class Meta:
        model = InvoiceItem
        fields = ['id','product','product_name','quantity','unit_price','subtotal']


class InvoiceSerializer(serializers.ModelSerializer):
    items = InvoiceItemSerializer(many=True)
    total = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)
    customer_name = serializers.CharField(source='customer.name', read_only=True)

    class Meta:
        model = Invoice
        fields = ['id','invoice_number','customer','customer_name','status','created_at','items','total']
        read_only_fields = ['company','created_by']

        def create(self, validated_data):
            items_data = validated_data.pop('items')
            with transaction.atomic():
                invoice = Invoice.objects.create(**validated_data)
                for item in items_data:
                    InvoiceItem.objects.create(invoice=invoice,**item)
                    product = item['product']
                    product.stock_quantity -= item['quantity']
                    product.save()
            return invoice

        def update(self, instance, validated_data):
            items_data = validated_data.pop('items',None)
            for attr , value in validated_data.items():
                setattr(instance,attr,value)
            instance.save()

            if items_data is not None:
                instance.items.all().delete()
                for item in items_data:
                    InvoiceItem.objects.create(invoice=instance, **item)
            return instance