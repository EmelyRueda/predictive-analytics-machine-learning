from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler


def create_knn_pipeline(n_neighbors=5):
    """
    Crea un pipeline de clasificación KNN que integra
    la estandarización de datos y el modelo predictivo.

    Parameters
    ----------
    n_neighbors : int
        Número de vecinos utilizados por el algoritmo.

    Returns
    -------
    Pipeline
        Pipeline de preprocesamiento y clasificación.
    """

    pipeline = Pipeline([
        ("scaler", StandardScaler()),
        ("knn", KNeighborsClassifier(
            n_neighbors=n_neighbors
        ))
    ])

    return pipeline