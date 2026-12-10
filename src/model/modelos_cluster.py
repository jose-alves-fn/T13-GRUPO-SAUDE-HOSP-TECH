"""Modelos de clusterização customizados compatíveis com scikit-learn e joblib."""

from __future__ import annotations

import numpy as np
from scipy.spatial.distance import cdist
from sklearn.base import BaseEstimator, ClusterMixin
from sklearn.utils.validation import check_array, check_is_fitted


class KMedianas(ClusterMixin, BaseEstimator):
    """Agrupamento K-Medianas usando distância Manhattan (L1) e medianas por coordenada."""

    def __init__(
        self,
        n_clusters: int = 3,
        max_iter: int = 300,
        n_init: int = 10,
        tol: float = 1e-4,
        random_state: int | None = None,
    ) -> None:
        self.n_clusters = n_clusters
        self.max_iter = max_iter
        self.n_init = n_init
        self.tol = tol
        self.random_state = random_state

    def _inicializar_centros(self, X: np.ndarray, rng: np.random.Generator) -> np.ndarray:
        n_amostras = X.shape[0]
        indices = [int(rng.integers(n_amostras))]
        for _ in range(1, self.n_clusters):
            distancias = cdist(X, X[indices], metric="cityblock").min(axis=1)
            probs = distancias**2
            soma = probs.sum()
            if soma <= 0:
                restantes = [i for i in range(n_amostras) if i not in indices]
                indices.append(int(rng.choice(restantes)) if restantes else int(rng.integers(n_amostras)))
            else:
                indices.append(int(rng.choice(n_amostras, p=probs / soma)))
        return X[indices].copy()

    def fit(self, X: np.ndarray, y: np.ndarray | None = None) -> KMedianas:
        X = check_array(X, dtype=float)
        n_amostras = X.shape[0]
        if self.n_clusters > n_amostras:
            raise ValueError(f"n_clusters ({self.n_clusters}) maior que o número de amostras ({n_amostras}).")

        rng = np.random.default_rng(self.random_state)
        melhor_inercia = np.inf
        melhores_centros = None
        melhores_rotulos = None
        melhor_n_iter = 0

        for _ in range(self.n_init):
            centros = self._inicializar_centros(X, rng)
            rotulos = np.zeros(n_amostras, dtype=int)

            for iteracao in range(1, self.max_iter + 1):
                distancias = cdist(X, centros, metric="cityblock")
                rotulos = np.argmin(distancias, axis=1)

                novos_centros = centros.copy()
                for k in range(self.n_clusters):
                    mascara = rotulos == k
                    if np.any(mascara):
                        novos_centros[k] = np.median(X[mascara], axis=0)
                    else:
                        novos_centros[k] = X[int(rng.integers(n_amostras))]

                deslocamento = np.max(np.abs(novos_centros - centros))
                centros = novos_centros
                if deslocamento <= self.tol:
                    break

            distancias_finais = cdist(X, centros, metric="cityblock")
            rotulos = np.argmin(distancias_finais, axis=1)
            inercia = float(distancias_finais[np.arange(n_amostras), rotulos].sum())

            if inercia < melhor_inercia:
                melhor_inercia = inercia
                melhores_centros = centros
                melhores_rotulos = rotulos
                melhor_n_iter = iteracao

        self.cluster_centers_ = melhores_centros
        self.labels_ = melhores_rotulos
        self.inertia_ = melhor_inercia
        self.n_iter_ = melhor_n_iter
        return self

    def predict(self, X: np.ndarray) -> np.ndarray:
        check_is_fitted(self, ["cluster_centers_"])
        X = check_array(X, dtype=float)
        distancias = cdist(X, self.cluster_centers_, metric="cityblock")
        return np.argmin(distancias, axis=1)


class KMedoides(ClusterMixin, BaseEstimator):
    """Agrupamento K-Medoides por iteração de Voronoi (Park & Jun, 2009)."""

    def __init__(
        self,
        n_clusters: int = 3,
        metric: str = "euclidean",
        max_iter: int = 300,
        n_init: int = 10,
        random_state: int | None = None,
    ) -> None:
        self.n_clusters = n_clusters
        self.metric = metric
        self.max_iter = max_iter
        self.n_init = n_init
        self.random_state = random_state

    def _inicializar_medoides(self, distancias: np.ndarray, rng: np.random.Generator) -> np.ndarray:
        n = len(distancias)
        medoides = [int(rng.integers(n))]
        for _ in range(1, self.n_clusters):
            proximidade = distancias[:, medoides].min(axis=1)
            probabilidade = proximidade**2
            soma = probabilidade.sum()
            if soma <= 0:
                candidatos = [i for i in range(n) if i not in medoides]
                medoides.append(int(rng.choice(candidatos)) if candidatos else int(rng.integers(n)))
            else:
                medoides.append(int(rng.choice(n, p=probabilidade / soma)))
        return np.array(medoides, dtype=int)

    def fit(self, X: np.ndarray, y: np.ndarray | None = None) -> KMedoides:
        X = check_array(X, dtype=float)
        n_amostras = X.shape[0]
        if self.n_clusters > n_amostras:
            raise ValueError(f"n_clusters ({self.n_clusters}) maior que o número de amostras ({n_amostras}).")

        distancias = (
            X if self.metric == "precomputed" else cdist(X, X, metric=self.metric)
        )
        rng = np.random.default_rng(self.random_state)

        melhor_custo = np.inf
        melhores_indices = None
        melhores_rotulos = None
        melhor_n_iter = 0

        for _ in range(self.n_init):
            medoides = self._inicializar_medoides(distancias, rng)
            rotulos = np.zeros(n_amostras, dtype=int)

            for iteracao in range(1, self.max_iter + 1):
                rotulos = np.argmin(distancias[:, medoides], axis=1)
                novos = medoides.copy()

                for grupo in range(self.n_clusters):
                    indices = np.flatnonzero(rotulos == grupo)
                    if len(indices) == 0:
                        continue
                    interno = distancias[np.ix_(indices, indices)].sum(axis=1)
                    novos[grupo] = indices[int(np.argmin(interno))]

                if np.array_equal(np.sort(novos), np.sort(medoides)):
                    medoides = novos
                    break
                medoides = novos

            rotulos = np.argmin(distancias[:, medoides], axis=1)
            custo = float(distancias[np.arange(n_amostras), medoides[rotulos]].sum())

            if custo < melhor_custo:
                melhor_custo = custo
                melhores_indices = medoides
                melhores_rotulos = rotulos
                melhor_n_iter = iteracao

        self.medoid_indices_ = melhores_indices
        self.cluster_centers_ = X[melhores_indices].copy() if self.metric != "precomputed" else None
        self.labels_ = melhores_rotulos
        self.inertia_ = melhor_custo
        self.n_iter_ = melhor_n_iter
        return self

    def predict(self, X: np.ndarray) -> np.ndarray:
        check_is_fitted(self, ["medoid_indices_"])
        X = check_array(X, dtype=float)
        if self.metric == "precomputed":
            return np.argmin(X[:, self.medoid_indices_], axis=1)
        distancias = cdist(X, self.cluster_centers_, metric=self.metric)
        return np.argmin(distancias, axis=1)