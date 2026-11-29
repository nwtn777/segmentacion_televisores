"""
Descarga el dataset público "ENERGY STAR Certified Televisions" (EPA, EE. UU.)
y lo guarda en data/raw/televisores_energy_star.csv

Uso (desde la carpeta raíz del proyecto):
    python src/descargar_datos.py
"""
from pathlib import Path

import pandas as pd
import requests

RAIZ = Path(__file__).resolve().parents[1]
DESTINO = RAIZ / "data" / "raw" / "televisores_energy_star.csv"

# Endpoint SODA: devuelve las columnas con nombres "técnicos" (fieldName),
# más cómodos para programar que los nombres visibles del portal.
URL_API = "https://data.energystar.gov/resource/pd96-rr3d.csv"
# Plan B: exportación completa del portal (nombres visibles de las columnas).
URL_EXPORT = "https://data.energystar.gov/api/views/pd96-rr3d/rows.csv?accessType=DOWNLOAD"

# Equivalencia nombre visible -> fieldName, por si se usa el plan B.
MAPA_COLUMNAS = {
    "ENERGY STAR Unique ID": "pd_id",
    "Brand Name": "brand_name",
    "Model Name": "model_name",
    "Model Number": "model_number",
    "Product Type": "product_type",
    "Application": "application",
    "Display Type": "display_type",
    "Backlight Technology Type": "backlight_technology_type",
    "Diagonal Viewable Screen Size (in.)": "diagonal_viewable_screen_size_inches",
    "Screen Area (sq. in.)": "screen_area_square_inches",
    "Native Horizontal Resolution (pixels)": "native_horizontal_resolution_pixels",
    "Native Vertical Resolution (pixels)": "native_vertical_resolution_pixels",
    "Resolution Format": "resolution_format",
    "High Contrast Ratio (HCR) Display": "high_contrast_ratio_hcr_display",
    "Automatic Brightness Control": "automatic_brightness_control",
    "Average On Mode Power Consumption for Certification (watts)": "power_consumption_in_on_mode_watts",
    "Maximum Average On Mode Power for Certification (watts)": "maximum_on_mode_power_for_certification_watts",
    "Reported Annual Energy Consumption (kWh)": "reported_annual_energy_consumption_kwh",
    "Measured Standby Mode Power (Watts)": "measured_standby_mode_power_w",
    "Date Certified": "date_qualified",
    "Markets": "markets",
}


def descargar() -> pd.DataFrame:
    DESTINO.parent.mkdir(parents=True, exist_ok=True)
    try:
        print("Descargando desde la API de ENERGY STAR...")
        df = pd.read_csv(f"{URL_API}?$limit=100000")
    except Exception as e:  # noqa: BLE001
        print(f"La API falló ({e}). Probando con la exportación completa...")
        r = requests.get(URL_EXPORT, timeout=120)
        r.raise_for_status()
        tmp = DESTINO.with_suffix(".tmp.csv")
        tmp.write_bytes(r.content)
        df = pd.read_csv(tmp).rename(columns=MAPA_COLUMNAS)
        tmp.unlink()
    df.to_csv(DESTINO, index=False)
    print(f"Listo: {len(df):,} modelos y {df.shape[1]} columnas -> {DESTINO}")
    return df


if __name__ == "__main__":
    descargar()
