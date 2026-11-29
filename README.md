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
Después abre [el notebook](notebooks/segmentacion_televisores.ipynb) y ejecuta todas las celdas en orden. Los CSV descargados y procesados se excluyen de Git; el notebook descarga el catálogo público vigente, así que los resultados pueden cambiar con futuras actualizaciones de ENERGY STAR.

## Resultados

En la instantánea analizada, el modelo identifica tres segmentos: televisores 4K grandes, compactos HD/Full HD y televisores 4K medianos. El análisis principal excluye el consumo en standby para conservar 122 de los 175 modelos; el análisis con standby se conserva como comparación y contiene 59.

- Los compactos utilizan una mediana del 59 % de su límite de consumo; los dos grupos 4K, del 86-87 %.
- Una reducción hipotética del 10 % en el límite vigente situaría a 31 de los 122 modelos por encima del nuevo umbral.
- Dentro de los televisores 4K, los LCD están más cerca del límite (92 %) que los OLED (86-88 %) y los QLED (77-83 %).

![Clusters principales: análisis sin standby](reports/figuras/clusters_variables_reales_sin_standby.png)

## Limitaciones
- Datos del mercado de EE. UU.
- Solo incluye modelos certificados, así que no hay modelos que incumplan.
- K-means supone clusters de forma aproximadamente esférica.

## Autor
David — Maestría en Inteligencia de Negocios y Ciencia de Datos, UDLA.
