from rest_framework import serializers
from .models import Person, Invoice

#  _____ _______         _                      _
# |_   _|__   __|       | |                    | |
#   | |    | |_ __   ___| |___      _____  _ __| | __  ___ ____
#   | |    | | '_ \ / _ \ __\ \ /\ / / _ \| '__| |/ / / __|_  /
#  _| |_   | | | | |  __/ |_ \ V  V / (_) | |  |   < | (__ / /
# |_____|  |_|_| |_|\___|\__| \_/\_/ \___/|_|  |_|\_(_)___/___|
#
#                      ___ ___ ___
#                     | . |  _| . |  LICENCE
#                     |  _|_| |___|
#                     |_|
#
#    REKVALIFIKAČNÍ KURZY  <>  PROGRAMOVÁNÍ  <>  IT KARIÉRA
#
# Tento zdrojový kód je součástí profesionálních IT kurzů na
# WWW.ITNETWORK.CZ
#
# Kód spadá pod licenci PRO obsahu a vznikl díky podpoře
# našich členů. Je určen pouze pro osobní užití a nesmí být šířen.
# Více informací na https://www.itnetwork.cz/licence
#

class PersonSerializer(serializers.ModelSerializer):
    _id = serializers.IntegerField(source="id", read_only=True)
    identificationNumber = serializers.CharField(default=None)

    class Meta:
        model = Person
        fields = [
            'name', 'identificationNumber', 'taxNumber', 'accountNumber',
            'bankCode', 'iban', 'telephone', 'mail', 'street', 'zip',
            'city', 'country', 'note', '_id'
        ]
    
    identificationNumber = serializers.CharField(required=False, allow_blank=True)

    def update(self, instance, validated_data):
        instance.hidden = True
        instance.save()
        validated_data.pop('hidden', None)
        return Person.objects.create(**validated_data, hidden=False)


class InvoiceSerializer(serializers.ModelSerializer):
    _id = serializers.IntegerField(source="id", read_only=True)

    seller = serializers.PrimaryKeyRelatedField(queryset=Person.objects.all())
    buyer = serializers.PrimaryKeyRelatedField(queryset=Person.objects.all())

    class Meta:
        model = Invoice
        fields = [
            'invoiceNumber', 'seller', 'buyer', 'issued', 'dueDate', 'product', 'price',
            'vat', 'note', "_id",
        ]

    def to_internal_value(self, data):
        if isinstance(data.get('seller'), dict) and '_id' in data['seller']:
            data['seller'] = data['seller']['_id']
        if isinstance(data.get('buyer'), dict) and '_id' in data['buyer']:
            data['buyer'] = data['buyer']['_id']

        return super().to_internal_value(data)

    def to_representation(self, instance):
        data = super().to_representation(instance)

        data['seller'] = PersonSerializer(instance.seller).data
        data['buyer'] = PersonSerializer(instance.buyer).data

        return data

    def update(self, instance, validated_data):
        validated_data.pop('invoiceNumber', None)
        return super().update(instance, validated_data)
