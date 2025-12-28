from rest_framework.routers import DefaultRouter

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

class SlashOptionalRouter(DefaultRouter):
    def __init__(self):
        super().__init__()
        self.trailing_slash = '/?'
