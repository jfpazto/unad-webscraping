from fastapi import FastAPI, HTTPException, Query
from service.falabella_service import FalabellaService
from service.mercados_disponibles import TiendasDisponibles
from service.exito_service import ExitoService
from service.homecenter_service import HomecenterService
from service.olimpica_service import OlimipicaService
from pathlib import Path
import pandas as pd
import sys

sys.path.append(str(Path(__file__).resolve().parents[1]))

class MarketScrapingAPI:
    def __init__(self):
        self.app = FastAPI(
            title="Market Scraping",
            description="Scraping in different markets in Colombia",
            version="1.0.0"
        )
        self.exito_service = ExitoService()
        self.homecenter_service = HomecenterService()
        self.falabella_service = FalabellaService()
        self.tiendas_disponibles = TiendasDisponibles()
        self.tienda_olimpica = OlimipicaService()
        
        self.add_routes()

    def add_routes(self):
        @self.app.get("/homecenter/categorias")
        def obtener_categorias():
            return self.homecenter_service.obtener_categorias()

        @self.app.get("/homecenter/productos")
        def obtener_productos():
            try:
                productos = self.homecenter_service.obtener_productos()
                productos.to_csv("homecenter.csv", index=False)
                total_productos = len(productos)
                return {"message": f"Total de productos obtenidos: {total_productos}"}
            except TypeError as e:
                raise HTTPException(status_code=500, detail=f"Error al obtener productos para tienda HomeCenter: {e}")

        @self.app.get("/falabella/productos")
        def obtener_productos_falabella():
            productos_falabella=self.falabella_service.retorna_productos_falabella()
            df=productos_falabella
            df.to_csv("falabella.csv",index=False)
            print("Productos Guardados")
            

        @self.app.get("/mercados")
        def obtener_mercados_disponibles():
            return self.tiendas_disponibles.retorna_mercados_disponibles()

        @self.app.get("/exito/productos")
        def obtener_productos_exito():
            try:
                productos = self.exito_service.retorna_productos_exito()
                productos.to_csv("exito.csv",index=False)
            except Exception as e:
                raise HTTPException(status_code=500, detail=f"Error al obtener productos de Exito: {e}")
        @self.app.get("/olimpica/products")
        def obtiene_prodcutos_olimpica():
            try:
                productos = self.tienda_olimpica.extrae_productos_olimpica()
                productos.to_csv("olimpica.csv", index=False)
                total_productos = len(productos)
                return {"message": f"Total de productos obtenidos: {total_productos}"}
            except TypeError as e:
                raise HTTPException(status_code=500, detail=f"Error al obtener productos para tienda olimpica: {e}")



# Instancia de la clase para exponer la aplicación
market_scraping_api = MarketScrapingAPI()
app = market_scraping_api.app