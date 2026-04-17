bth-ml-traceability/
├── .github/
│   └── workflows/          # Aqui vai o CI/CD (GitHub Actions)
├── data/
│   ├── raw/                # O dataset original intocável (Read-only)
│   └── interim/            # Dados após a discretização (Rastreabilidade)
├── src/                    # O código fonte do pipeline
│   ├── __init__.py
│   ├── config.py           # Variáveis de ambiente e caminhos fixos
│   ├── data_loader.py      # Script para ingestão e limpeza
│   └── discretizer.py      # A lógica central da sua dissertação traduzida
├── tests/                  # Testes unitários (Verificação)
│   ├── __init__.py
│   └── test_discretizer.py
├── docs/                   # Onde vamos redigir o artigo (Markdown/LaTeX)
├── pyproject.toml          # O "coração" das dependências
└── README.md


# Inicialize o repositório 
git init

# Crie um ambiente virtual
python3 -m venv .venv

# Ative o ambiente virtual (crucial para o isolamento)
source .venv/bin/activate

# Rode o pip com ASPAS duplas ao redor do pacote
pip install -e ".[dev]"
