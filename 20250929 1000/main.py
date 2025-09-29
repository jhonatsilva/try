import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Caminho da pasta onde está o arquivo
pasta = r"C:\Users\dasil\Desktop\20250929 1000\TopMovies"

# Procurar pelo primeiro arquivo CSV na pasta
csv_files = [f for f in os.listdir(pasta) if f.endswith(".csv")]
if not csv_files:
    raise FileNotFoundError("Nenhum arquivo .csv encontrado na pasta!")

# Pega o primeiro CSV encontrado
csv_path = os.path.join(pasta, csv_files[0])
print(f"Arquivo encontrado: {csv_path}")

# 1. Leitura do dataset
df = pd.read_csv(csv_path)

# 2. Tratamento inicial
df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]
df = df.dropna()

# 3. Exploração inicial
print("\n Estatísticas descritivas (numéricas):")
print(df.describe())

print("\n Mediana de cada coluna numérica:")
print(df.median(numeric_only=True))

print("\n Contagem de valores por coluna categórica:")
print(df.describe(include=["object"]))

# Média geral de rating
media_rating = df["rating"].mean()
print(f"\nMédia de rating: {media_rating:.2f}")

# Criar coluna 'decade'
df["decade"] = (df["year"] // 10) * 10

# 4. Visualizações

# --- Gráfico de Barras: Filmes por Década ---
plt.figure(figsize=(10,5))
sns.countplot(x="decade", data=df, palette="viridis")
plt.title("Distribuição de filmes por década")
plt.xlabel("Década")
plt.ylabel("Quantidade de filmes")
plt.xticks(rotation=45)
plt.show()

# --- Gráfico de Linha: Evolução da Média de Rating por Década ---
ratings_decada = df.groupby("decade")["rating"].mean()
plt.figure(figsize=(10,5))
ratings_decada.plot(marker="o", linestyle="-", color="blue")
plt.title("Média de Rating por Década")
plt.xlabel("Década")
plt.ylabel("Média de Rating")
plt.grid(True)
plt.show()

# --- Gráfico de Pizza: Top 5 Diretores ---
top5_directors = df["director"].value_counts().head(5)
plt.figure(figsize=(7,7))
plt.pie(top5_directors.values, labels=top5_directors.index, autopct="%1.1f%%", startangle=140)
plt.title("Proporção dos Top 5 Diretores mais presentes")
plt.show()

