import pandas as pd
import os
import logging

# Configuração de Log para rastreabilidade (A BTH adora isso)
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)


class DataLoader:
    """
    Classe responsável por carregar e garantir a integridade dos dados brutos.
    Isso cumpre o requisito de 'Data Lineage' para IA Confiável.
    """

    def __init__(self, file_path: str):
        self.file_path = file_path
        self.data = None

    def carregar_dados(self) -> pd.DataFrame:
        """Carrega os dados e verifica se o arquivo existe."""
        if not os.path.exists(self.file_path):
            logging.error(f"Arquivo não encontrado: {self.file_path}")
            raise FileNotFoundError(f"O dataset {self.file_path} é obrigatório.")

        logging.info(f"Carregando dados do arquivo: {self.file_path}")
        self.data = pd.read_csv(self.file_path)
        logging.info(
            f"Dados carregados com sucesso. Linhas: {self.data.shape[0]}, Colunas: {self.data.shape[1]}"
        )

        return self.data

    def limpar_dados(self) -> pd.DataFrame:
        """
        Executa a limpeza inicial (pré-processamento).
        Aqui removemos valores nulos e duplicados antes da discretização.
        """
        if self.data is None:
            raise ValueError(
                "Os dados não foram carregados. Chame carregar_dados() primeiro."
            )

        linhas_iniciais = len(self.data)

        # Remove valores nulos e duplicatas
        df_limpo = self.data.dropna().drop_duplicates()

        linhas_removidas = linhas_iniciais - len(df_limpo)
        logging.info(
            f"Limpeza concluída. {linhas_removidas} registros corrompidos/duplicados foram removidos."
        )

        return df_limpo
