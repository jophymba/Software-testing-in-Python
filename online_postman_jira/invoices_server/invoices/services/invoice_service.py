from datetime import datetime
from django.db.models import Sum
from ..models import Invoice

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

class InvoiceService:
    @staticmethod
    def _safe_sum(queryset):
        return queryset.aggregate(total=Sum('price'))['total'] or 0

    @staticmethod
    def calculate_basic_statistics():
        current_year = datetime.now().year

        all_time_sum = InvoiceService._safe_sum(Invoice.objects.all())
        current_year_sum = InvoiceService._safe_sum(
            Invoice.objects.filter(issued__year=current_year)
        )

        return {
            'allTimeSum': all_time_sum,
            'currentYearSum': current_year_sum,
        }
