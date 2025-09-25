import pandas as pd
from pathlib import Path

# Caminho para o arquivo de dados
data_path = Path(__file__).parent / "data" / "Microdados_Enade_2023" / "DADOS" / "microdados2023_arq1.txt"

# Lê o arquivo TXT como CSV (ajuste o separador se necessário)
df = pd.read_csv(data_path, sep="\t")  # ou sep="," se for separado por vírgula

# Mostra as primeiras linhas
print(df.head())
