import pytest
import pandas as pd
import numpy as np
from src.discretizer import Discretizer


def test_ewd_discretization():
    # Exemplo validado contra o cálculo da seção 2.2.1 da dissertação
    df = pd.DataFrame({"val": [4.3, 5.0, 5.5, 6.0, 6.7, 7.0, 7.9]})
    # min = 4.3, max = 7.9
    # R = 3
    # w = (7.9 - 4.3) / 3 = 1.2
    # c1 = 4.3 + 1.2 = 5.5
    # c2 = 5.5 + 1.2 = 6.7

    discretizer = Discretizer(n_bins=3)
    df_disc = discretizer.fit_transform_ewd(df, ["val"])

    cuts = discretizer.cut_points["val"]
    assert np.isclose(cuts[0], 5.5)
    assert np.isclose(cuts[1], 6.7)

    # 4.3, 5.0, 5.5 -> Faixa 1
    # 6.0, 6.7 -> Faixa 2
    # 7.0, 7.9 -> Faixa 3
    assert list(df_disc["val"]) == [1, 1, 1, 2, 2, 3, 3]


def test_efd_discretization():
    # Simulação da discretização por frequência baseada em elementos distintos
    # 9 valores distintos para R=3 -> lambda = 9/3 = 3
    vals = [10, 20, 30, 40, 50, 60, 70, 80, 90]
    df = pd.DataFrame({"val": vals})

    discretizer = Discretizer(n_bins=3)
    df_disc = discretizer.fit_transform_efd(df, ["val"])

    cuts = discretizer.cut_points["val"]
    # 3º elemento = 30 (limite da 1ª faixa)
    # 6º elemento = 60 (limite da 2ª faixa)
    assert cuts == [30, 60]

    # Distribuição das faixas
    assert list(df_disc["val"]) == [1, 1, 1, 2, 2, 2, 3, 3, 3]
