import pandas as pd
import numpy as np
from django.db.models import Sum
from ..models import Person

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

class PersonService:
    @staticmethod
    def calculate_revenue_growth(invoices_iterator):
        data = []
        for name, price, issued in invoices_iterator:
            if issued:
                year_month = issued.strftime('%Y-%m')
                data.append((name, year_month, float(price)))

        if not data:
            return []

        df = pd.DataFrame(data, columns=['company', 'year_month', 'price'])
        grouped = df.groupby(['company', 'year_month'], as_index=False)['price'].sum()
        grouped.sort_values(['company', 'year_month'], inplace=True)

        prices = grouped['price'].to_numpy()
        companies = grouped['company'].to_numpy()

        prev_revenue = np.roll(prices, 1)
        prev_revenue[companies != np.roll(companies, 1)] = np.nan

        with np.errstate(divide='ignore', invalid='ignore'):
            growth_rate = (prices - prev_revenue) / prev_revenue * 100
            growth_rate = np.round(growth_rate, 2)
            growth_rate[~np.isfinite(growth_rate)] = np.nan

        grouped['prev_revenue'] = prev_revenue
        grouped['growth_rate'] = growth_rate

        return grouped.fillna('').to_dict(orient='records')

    @staticmethod
    def get_person_revenue_stats():
        stats = Person.objects.filter(hidden=False).annotate(
            revenue=Sum('invoices_sold__price')
        ).values('id', 'name', 'revenue')

        return [
            {
                'personId': person['id'],
                'personName': person['name'],
                'revenue': person['revenue'] or 0
            }
            for person in stats
        ]
