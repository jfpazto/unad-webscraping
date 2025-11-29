from scrapers.homecenter_scraper import get_homecenter_products
from utils.io_utils import save_json
from processors.homecenter_processors import processors_homecenter_products, export_dataframe, extrae_categoria_por_id
from scrapers.homecenter_categories_scrapper import get_homecenter_categories
from service.homecenter_service import obtener_categorias_homecenter
def main():
    print("Extrayendo data HomeCenter")
    data=get_homecenter_products()
    print("Guardando data HomeCenter")
    save_json(data, "data/homecenter.json")
    processors_homecenter_products("data/homecenter.json")
    export_dataframe(processors_homecenter_products("data/homecenter.json"), "data/homecenter.csv", "csv")
    #export_dataframe(get_homecenter_categories(),
    save_json(obtener_categorias_homecenter(), "data/homecenter_categorias.json")
    #extrae_categoria_por_id(1)
if __name__ == "__main__":
    main()
