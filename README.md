# Segmentación de televisores con K-means

Proyecto de portafolio: aprendizaje no supervisado aplicado a datos públicos de eficiencia energética de televisores.

## Pregunta
¿Qué familias técnicas y energéticas de televisores existen en el mercado certificado, y qué tan cerca está cada familia del límite de consumo permitido?

## Datos
[ENERGY STAR Certified Televisions](https://data.energystar.gov/d/pd96-rr3d), publicado por la EPA de EE. UU. bajo licencia de datos abiertos. El script `src/descargar_datos.py` lo descarga automáticamente.

## Variables usadas en el modelo
| Variable | Descripción |
|---|---|
| `pulgadas` | Diagonal de la pantalla |
| `megapixeles` | Resolución nativa (ancho × alto / 1 000 000) |
| `w_por_100_pulg2` | Potencia en modo encendido por cada 100 pulg² de pantalla |
| `uso_del_limite` | Potencia medida ÷ potencia máxima permitida para certificar |
| `standby_w` | Potencia en modo de espera |

## Método
1. Limpieza y control de duplicados
2. Ingeniería de variables
3. Recorte de extremos, transformación logarítmica y estandarización
4. Elección de *k* con el método del codo y el coeficiente de silueta
5. K-means
6. Visualización de los grupos con las variables reales (PCA solo como anexo)
7. Perfil e interpretación de cada segmento

## Estructura
```
segmentacion-televisores/
├── data/
│   ├── raw/            # datos descargados (no se suben a GitHub)
│   └── processed/      # resultado con el cluster de cada modelo
├── notebooks/
│   └── segmentacion_televisores.ipynb
├── reports/figuras/    # gráficos exportados
├── src/
│   └── descargar_datos.py
├── requirements.txt
└── README.md
```

## Cómo ejecutarlo
```bash
python -m venv .venv
# Windows:      .venv\Scripts\activate
# macOS/Linux:  source .venv/bin/activate
pip install -r requirements.txt
python src/descargar_datos.py
```
Después abre `notebooks/segmentacion_televisores.ipynb` y ejecuta todas las celdas.

## Resultados
*(Completar después de correr el notebook: número de segmentos, nombre y descripción de cada uno, gráfico principal.)*

![Clusters](reports/figuras/clusters_variables_reales.png)

## Limitaciones
- Datos del mercado de EE. UU.
- Solo incluye modelos certificados, así que no hay modelos que incumplan.
- K-means supone clusters de forma aproximadamente esférica.

## Autor
David — Maestría en Inteligencia de Negocios y Ciencia de Datos, UDLA.
