from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend
import django_filters
from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework import status
from ..models import Invoice
from ..serializer import InvoiceSerializer
from ..services.invoice_service import InvoiceService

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

class InvoiceFilter(django_filters.FilterSet):
    buyerID = django_filters.NumberFilter(field_name='buyer', lookup_expr='exact')
    sellerID = django_filters.NumberFilter(field_name='seller', lookup_expr='exact')
    product = django_filters.CharFilter(field_name='product', lookup_expr='icontains')
    minPrice = django_filters.NumberFilter(field_name='price', lookup_expr='gte')
    maxPrice = django_filters.NumberFilter(field_name='price', lookup_expr='lte')
    limit = django_filters.NumberFilter(method='filter_limit')

    def filter_limit(self, queryset, name, value):
        return queryset[:value]

    class Meta:
        model = Invoice
        fields = ['buyerID', 'sellerID', 'product', 'minPrice', 'maxPrice']


class InvoiceViewSet(viewsets.ModelViewSet):
    queryset = Invoice.objects.all()
    serializer_class = InvoiceSerializer
    filter_backends = (DjangoFilterBackend,)
    filterset_class = InvoiceFilter
    search_fields = ['product']

    @action(detail=False, methods=['get'], url_path='statistics')
    def get_statistics(self, request):
        statistics = InvoiceService.calculate_basic_statistics()
        return Response(statistics, status=status.HTTP_200_OK)

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        self.perform_destroy(instance)
        return Response(status=status.HTTP_204_NO_CONTENT)

    def perform_destroy(self, instance):
        instance.delete()
