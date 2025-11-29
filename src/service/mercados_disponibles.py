import json
class TiendasDisponibles:
    def __init__(self):
        self.tiendas = {
            1: 'Homecenter',
            2: 'Falabella',
            3: 'Alkosto',
            4: 'Exito',
            5: 'Ktronix',
            6: 'Mercadolibre',
            7: 'Olimpica'
        }
    def retorna_mercados_disponibles(self):
        return dict_mercados