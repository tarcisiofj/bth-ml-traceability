import pandas as pd
import numpy as np
import logging

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)


class Discretizer:
    """
    Implementa as técnicas de discretização EWD e EFD conforme a dissertação:
    'Uso de Algoritmos de Aprendizado de Máquina Supervisionado para Rotulação de Dados'
    """

    def __init__(self, n_bins: int = 3):
        self.n_bins = n_bins
        self.cut_points = {}  # Armazena os pontos de corte para rastreabilidade
        self.metadata = {}  # Armazena metadados adicionais das faixas

    def fit_transform_ewd(self, df: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
        """
        Equal Width Discretization (EWD)
        Divide o intervalo contínuo em R faixas de larguras iguais.
        w = (b - a) / R
        """
        df_disc = df.copy()
        R = self.n_bins

        for col in columns:
            a = df[col].min()
            b = df[col].max()
            w = (b - a) / R

            # Calculando pontos de corte (Equação 2.12)
            cuts = [a + i * w for i in range(1, R)]

            # Limites para a função cut do pandas [-inf, c1, c2, ..., inf]
            bin_edges = [-np.inf] + cuts + [np.inf]

            # Rastreabilidade e metadados
            self.cut_points[col] = cuts
            self.metadata[col] = {
                "method": "EWD",
                "w": w,
                "min": a,
                "max": b,
                "bin_edges": bin_edges,
            }

            # Os Rótulos (labels) da discretização serão os índices (1, 2, ..., R)
            labels = list(range(1, R + 1))
            df_disc[col] = pd.cut(
                df[col], bins=bin_edges, labels=labels, include_lowest=True
            )

            logging.info(f"Coluna '{col}' discretizada (EWD). Cortes: {cuts}")

        return df_disc

    def fit_transform_efd(self, df: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
        """
        Equal Frequency Discretization (EFD)
        Baseado em elementos DISTINTOS (lambda = xi / R).
        """
        df_disc = df.copy()
        R = self.n_bins

        for col in columns:
            # 1. Encontrar elementos distintos e ordená-los
            distinct_vals = np.sort(df[col].unique())
            xi = len(distinct_vals)

            # 2. Calcular lambda (Equação 2.13)
            lmbda = xi // R

            if lmbda == 0:
                actual_R = xi
                lmbda = 1
                logging.warning(
                    f"Coluna '{col}' tem menos valores distintos que faixas ({R})."
                )
            else:
                actual_R = R

            # 3. Pontos de corte (ci = v_[i * lambda]) (Equação 2.14)
            cuts = []
            for i in range(1, actual_R):
                # i * lmbda determina a posição. No python usamos (pos - 1) para o índice 0-based.
                idx = (i * lmbda) - 1
                if idx < len(distinct_vals):
                    cuts.append(distinct_vals[idx])

            bin_edges = [-np.inf] + cuts + [np.inf]

            # Rastreabilidade e metadados
            self.cut_points[col] = cuts
            self.metadata[col] = {
                "method": "EFD",
                "lambda": lmbda,
                "distinct_count": xi,
                "bin_edges": bin_edges,
            }

            labels = list(range(1, len(bin_edges)))
            df_disc[col] = pd.cut(
                df[col], bins=bin_edges, labels=labels, include_lowest=True
            )

            logging.info(f"Coluna '{col}' discretizada (EFD). Cortes: {cuts}")

        return df_disc

    def get_traceability_info(self) -> dict:
        """
        Retorna os metadados e limites de faixas para garantir a formação final
        do rótulo (ex: atributo + faixa de valor).
        """
        return self.metadata
