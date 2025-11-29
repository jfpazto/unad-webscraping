import os
import sys
from datetime import datetime
from pathlib import Path

# Agregar el directorio raíz del proyecto al path
project_root = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(project_root))
sys.path.insert(0, str(project_root / 'src'))

from src.service.exito_service import ExitoService
from src.service.falabella_service import FalabellaService
from src.service.homecenter_service import HomecenterService
from src.service.olimpica_service import OlimipicaService
from src.utils.s3_utils import S3Utils

def main():
    bucket_name = os.getenv('S3_BUCKET_NAME', 'webscraping-unad')
    s3_utils = S3Utils(bucket_name)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    # Inicializar servicios
    exito_service = ExitoService()
    falabella_service = FalabellaService()
    homecenter_service = HomecenterService()
    olimpica_service = OlimipicaService()
    
    stores = [
        ("exito", exito_service.retorna_productos_exito),
        ("falabella", falabella_service.retorna_productos_falabella),
        ("homecenter", homecenter_service.obtener_productos),
        ("olimpica", olimpica_service.extrae_productos_olimpica)
    ]
    
    print(f"🚀 Iniciando extracción batch - {timestamp}")
    
    for store_name, service_method in stores:
        try:
            print(f"📊 Extrayendo productos de {store_name}...")
            productos = service_method()
            key = f"productos/{store_name}/{timestamp}/{store_name}_productos.csv"
            s3_utils.upload_csv(productos, key)
            print(f"✅ {store_name}: {len(productos)} productos guardados")
        except Exception as e:
            print(f"❌ Error en {store_name}: {e}")
    
    print("🎉 Extracción batch completada")

if __name__ == "__main__":
    main()
