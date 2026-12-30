# Predictive Analytics and Machine Learning

## Descripción del proyecto

Este proyecto desarrolla e implementa diferentes modelos de Machine
Learning y análisis predictivo utilizando Python, con el objetivo de
identificar patrones, realizar predicciones y evaluar el rendimiento
de distintos algoritmos.

El proyecto integra fundamentos teóricos, análisis exploratorio de
datos, aprendizaje supervisado y pronóstico de series temporales,
aplicando buenas prácticas de desarrollo y evaluación de modelos.

## Objetivos

- Comprender los fundamentos del análisis predictivo.
- Implementar algoritmos de clasificación y regresión.
- Desarrollar modelos de pronóstico de series temporales.
- Evaluar modelos mediante métricas de rendimiento.
- Prevenir la fuga de información durante el entrenamiento.
- Interpretar y visualizar los resultados obtenidos.
- Organizar un proyecto reproducible de Machine Learning.

## Tecnologías utilizadas

| Tecnología | Aplicación |
|---|---|
| Python | Lenguaje de programación |
| Pandas | Manipulación y análisis de datos |
| NumPy | Operaciones numéricas |
| Matplotlib | Visualización de datos |
| Seaborn | Visualización estadística |
| Scikit-learn | Modelos de Machine Learning |
| Statsmodels | Modelos de series temporales |
| Jupyter Notebook | Desarrollo y experimentación |
| Visual Studio Code | Entorno de desarrollo |
| Git y GitHub | Control de versiones |

## Estructura del proyecto

```text
predictive-analytics-machine-learning/
│
├── notebooks/
│   ├── 01_fundamentals.ipynb
│   ├── 02_knn.ipynb
│   ├── 03_regression.ipynb
│   ├── 04_decision_tree.ipynb
│   └── 05_time_series.ipynb
│
├── results/
│   ├── 02_knn/
│   ├── 03_regression/
│   ├── 04_decision_tree/
│   └── 05_time_series/
│
├── src/
│   └── models.py
│
├── README.md
├── requirements.txt
└── .gitignore
```

Cada notebook puede ejecutarse de manera independiente y cuenta
con una organización específica para sus resultados.

## Modelos desarrollados

### 1. Fundamentos del análisis predictivo

Introducción a los conceptos fundamentales de Machine Learning,
análisis predictivo, clasificación, regresión y evaluación
de modelos.

### 2. K-Nearest Neighbors (KNN)

Implementación de un modelo de clasificación supervisada utilizando
el conjunto de datos Iris.

Metodología:

- Análisis exploratorio de datos.
- División estratificada de entrenamiento y prueba.
- Estandarización mediante StandardScaler.
- Implementación de Pipeline.
- Prevención de fuga de información.
- Evaluación mediante métricas de clasificación.

Resultados:

- Accuracy: 93.33 %.
- Predicciones correctas: 28 de 30.

### 3. Regresión lineal

Implementación de un modelo para estimar el rendimiento académico
de un estudiante según sus horas de estudio.

| Métrica | Resultado |
|---|---:|
| MAE | 1.52 |
| RMSE | 1.69 |
| R² | 0.9942 |

El modelo estima un incremento de aproximadamente 4.66 puntos
por cada hora adicional de estudio.

### 4. Regresión logística

Implementación de un modelo de clasificación binaria para
estimar si un estudiante aprobará un examen.

Resultados:

- Accuracy: 100 %.
- Predicciones correctas: 3 de 3.

Debido al tamaño reducido del conjunto de prueba, este resultado
no garantiza el mismo rendimiento con nuevos datos.

### 5. Árboles de decisión

Implementación de un modelo de clasificación para determinar
si un jugador de fútbol sería seleccionado según sus estadísticas.

Variables utilizadas:

- Goles.
- Asistencias.
- Faltas.

Resultados:

- Accuracy: 75 %.
- Predicciones correctas: 3 de 4.
- Profundidad máxima configurada: 3.

Se incorpora una visualización gráfica del árbol para facilitar
la interpretación de las decisiones del modelo.

### 6. Series temporales: ARIMA y SARIMA

Implementación de modelos estadísticos para pronosticar la
cantidad mensual de pasajeros aéreos utilizando el conjunto
de datos AirPassengers (1949-1960).

Distribución de los datos:

- Entrenamiento: 132 observaciones.
- Prueba: 12 observaciones.
- Frecuencia: mensual.

Comparación de resultados:

| Modelo | MAE | RMSE |
|---|---:|---:|
| ARIMA | 66.2417 | 91.2288 |
| SARIMA | 16.3175 | 21.1884 |

SARIMA presentó un mejor rendimiento predictivo:

- Reducción del MAE: 75.37 %.
- Reducción del RMSE: 76.77 %.

El modelo SARIMA fue seleccionado para generar un pronóstico
de los siguientes 12 meses debido a su capacidad para
representar patrones estacionales.

## Visualización de resultados

### Árbol de decisión

![Decision Tree](results/04_decision_tree/decision_tree.png)

### Pronóstico ARIMA

![ARIMA Forecast](results/05_time_series/arima_forecast.png)

### Pronóstico SARIMA

![SARIMA Forecast](results/05_time_series/sarima_forecast.png)

### Pronóstico futuro

![Future Forecast](results/05_time_series/future_forecast.png)

## Buenas prácticas implementadas

- Separación de datos de entrenamiento y prueba.
- Prevención de fuga de información.
- Estandarización mediante Pipeline.
- Reproducibilidad mediante semillas aleatorias.
- División cronológica para series temporales.
- Evaluación mediante múltiples métricas.
- Organización modular del código.
- Separación de resultados por metodología.
- Documentación e interpretación de resultados.

## Instalación y ejecución

### 1. Clonar el repositorio

```bash
git clone URL_DEL_REPOSITORIO
cd predictive-analytics-machine-learning
```

### 2. Crear un entorno virtual

```bash
python -m venv .venv
```

### 3. Activar el entorno virtual

Windows:

```bash
.venv\Scripts\activate
```

Linux o macOS:

```bash
source .venv/bin/activate
```

### 4. Instalar las dependencias

```bash
pip install -r requirements.txt
```

### 5. Ejecutar los notebooks

Abrir el proyecto en Visual Studio Code, seleccionar el entorno
de Python correspondiente y ejecutar los notebooks ubicados
en la carpeta `notebooks`.

Los resultados se almacenarán en sus respectivas subcarpetas
dentro de `results`.

La sección de series temporales requiere conexión a Internet
para descargar el conjunto de datos.

## Conclusiones generales

El desarrollo de este proyecto permitió aplicar diferentes
técnicas de Machine Learning y análisis estadístico para
resolver problemas de clasificación, regresión y pronóstico.

Los resultados demostraron la importancia de seleccionar
un modelo adecuado según las características de los datos
y el objetivo del problema.

KNN presentó un buen rendimiento en la clasificación de
especies de Iris. Los modelos de regresión permitieron
analizar la relación entre las horas de estudio y el
rendimiento académico.

Los árboles de decisión facilitaron la interpretación de
las predicciones mediante reglas de clasificación.

En series temporales, SARIMA superó a ARIMA al incorporar
componentes estacionales, obteniendo menores errores
de pronóstico durante el período evaluado.

Asimismo, se evidenció la importancia de prevenir la fuga
de información, aplicar metodologías de evaluación adecuadas
y garantizar la reproducibilidad de los experimentos.

## Limitaciones

Algunos modelos fueron desarrollados utilizando conjuntos
de datos pequeños con fines académicos.

Por lo tanto, las métricas obtenidas no garantizan el mismo
rendimiento en escenarios reales.

El pronóstico futuro de SARIMA no pudo evaluarse contra
observaciones reales de 1961, ya que estas no se encuentran
disponibles en el conjunto de datos utilizado.

## Mejoras futuras

- Incorporar conjuntos de datos de mayor tamaño.
- Implementar validación cruzada.
- Optimizar hiperparámetros.
- Comparar con algoritmos adicionales.
- Incorporar intervalos de confianza en los pronósticos.
- Desarrollar aplicaciones interactivas para las predicciones.
- Explorar técnicas de Deep Learning.

## Competencias desarrolladas

- Machine Learning.
- Data Science.
- Predictive Analytics.
- Exploratory Data Analysis.
- Data Visualization.
- Supervised Learning.
- Time Series Forecasting.
- Model Evaluation.
- Python Programming.
- Statistical Modeling.

## Contexto académico

- Universidad: Universidad de la Costa (CUC).
- Programa: Ingeniería de Sistemas.
- Asignatura: Inteligencia Artificial.
- Año: 2026.

## Autores

- Emely Rueda Romero.
- Keyner de Avila.
- Luisa Mancilla.

Proyecto académico colaborativo, actualizado y estructurado
para portafolio profesional de Ciencia de Datos e
Inteligencia Artificial.