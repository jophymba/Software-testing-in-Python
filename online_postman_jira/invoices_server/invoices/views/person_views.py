from rest_framework import viewsets, status
from rest_framework.decorators import action
from django.shortcuts import get_object_or_404
from rest_framework.response import Response
from ..services.person_service import PersonService
from rest_framework.generics import ListAPIView

from ..models import Invoice
from ..serializer import Person
from ..serializer import PersonSerializer
from ..serializer import InvoiceSerializer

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

class PersonViewSet(viewsets.ModelViewSet):
    queryset = Person.objects.filter(hidden=False)
    serializer_class = PersonSerializer

    @action(detail=False, methods=['get'], url_path='revenue-growth')
    def get_revenue_growth(self, request):
        queryset = Invoice.objects.values_list('seller__name', 'price', 'issued').iterator()
        result = PersonService.calculate_revenue_growth(queryset)

        if not result:
            return Response({"message": "No data available for revenue growth analysis."}, status=status.HTTP_404_NOT_FOUND)

        return Response(result, status=status.HTTP_200_OK)

    @action(detail=False, methods=['get'], url_path='statistics')
    def get_person_statistics(self, request):
        result = PersonService.get_person_revenue_stats()
        return Response(result, status=status.HTTP_200_OK)

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.hidden = False # Chyba, při mazání máme nastavit atribut hidden na True
        instance.save(update_fields=["hidden"])
        return Response(status=status.HTTP_204_NO_CONTENT)


class SalesView(ListAPIView):
    serializer_class = InvoiceSerializer

    def get_queryset(self):
        person = get_object_or_404(Person, identificationNumber=self.kwargs['identificationNumber'], hidden=False)
        return Invoice.objects.filter(seller=person)


class PersonInvoiceBaseView(ListAPIView):
    serializer_class = InvoiceSerializer
    relation_field = None

    def get_queryset(self):
        person = get_object_or_404(Person, identificationNumber=self.kwargs['identificationNumber'], hidden=False)
        filter_kwargs = {self.relation_field: person}
        return Invoice.objects.filter(**filter_kwargs)


class SalesView(PersonInvoiceBaseView):
    relation_field = 'seller'


class PurchasesView(PersonInvoiceBaseView):
    relation_field = 'buyer'
