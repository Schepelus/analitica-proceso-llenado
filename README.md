# [Nombre del proyecto]

> Una frase: qué problema resuelve y para quién.

![Estado](https://img.shields.io/badge/estado-en%20curso-yellow)

## 1. Problema
- ¿Qué decisión de negocio o de proceso apoya este análisis?
- ¿Cómo se mide el éxito? (métrica principal y umbral)

## 2. Datos
- **Fuente:** [dataset abierto con enlace / datos sintéticos generados con `src/generar_datos.py`]
- **Tamaño:** N filas × M columnas · periodo
- **Diccionario de datos:** ver `docs/diccionario.md`
- **Confidencialidad:** no contiene datos de ninguna empresa.

## 3. Método
1. Calidad de datos y limpieza
2. Análisis exploratorio (EDA)
3. [Pruebas estadísticas / modelado / tablero]
4. Validación

## 4. Resultados
| Métrica | Línea base | Resultado |
|---------|-----------|-----------|
|         |           |           |

Hallazgos clave (3 viñetas máximo) e imagen o enlace al tablero.

## 5. Limitaciones y próximos pasos
- ...

## 6. Cómo ejecutarlo
```bash
git clone https://github.com/Schepelus/[repo].git
cd [repo]
python -m venv .venv
.venv\Scripts\activate        # Windows
pip install -r requirements.txt
python src/generar_datos.py
jupyter notebook notebooks/
```

## 7. Estructura
```
├── data/
│   ├── raw/          # datos originales (no se suben si pesan mucho)
│   └── processed/    # datos limpios
├── notebooks/        # 01_eda.ipynb, 02_modelo.ipynb ...
├── src/              # código reutilizable (.py)
├── reports/figures/  # gráficas para el README
├── docs/             # diccionario de datos, ficha del modelo
├── requirements.txt
└── README.md
```

## Autor
Saulo Pérez · [LinkedIn](https://www.linkedin.com/in/saulo-perez-57822331/) · [GitHub](https://github.com/Schepelus)
