# Importação das bibliotecas necessárias
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Configuração do estilo dos gráficos
sns.set_theme(style="whitegrid")

# Passo 1: Conectar ao banco de dados SQLite e criar a tabela com os dados de vendas
conexao = sqlite3.connect('dados_vendas.db')
cursor = conexao.cursor()

# Criação da tabela de vendas
cursor.execute("""
CREATE TABLE IF NOT EXISTS vendas1 (
    id_venda INTEGER PRIMARY KEY AUTOINCREMENT,
    data_venda DATE,
    produto TEXT,
    categoria TEXT,
    valor_venda REAL
)
""")

# Limpa dados anteriores para evitar duplicação caso execute mais de uma vez
cursor.execute("DELETE FROM vendas1")

# Inserção dos dados fornecidos no roteiro
dados_iniciais = [
    ('2023-01-01', 'Produto A', 'Eletrônicos', 1500.00),
    ('2023-01-05', 'Produto B', 'Roupas', 350.00),
    ('2023-02-10', 'Produto C', 'Eletrônicos', 1200.00),
    ('2023-03-15', 'Produto D', 'Livros', 200.00),
    ('2023-03-20', 'Produto E', 'Eletrônicos', 800.00),
    ('2023-04-02', 'Produto F', 'Roupas', 400.00),
    ('2023-05-05', 'Produto G', 'Livros', 150.00),
    ('2023-06-10', 'Produto H', 'Eletrônicos', 1000.00),
    ('2023-07-20', 'Produto I', 'Roupas', 600.00),
    ('2023-08-25', 'Produto J', 'Eletrônicos', 700.00),
    ('2023-09-30', 'Produto K', 'Livros', 300.00),
    ('2023-10-05', 'Produto L', 'Roupas', 450.00),
    ('2023-11-15', 'Produto M', 'Eletrônicos', 900.00),
    ('2023-12-20', 'Produto N', 'Livros', 250.00)
]

cursor.executemany("""
INSERT INTO vendas1 (data_venda, produto, categoria, valor_venda)
VALUES (?, ?, ?, ?)
""", dados_iniciais)

conexao.commit()
print("Banco de dados SQLite configurado e dados inseridos com sucesso!")

# Passo 2: Explorar e preparar os dados carregando para um DataFrame do Pandas
df_vendas = pd.read_sql("SELECT * FROM vendas1", conexao)

print("\n--- Visualização Inicial dos Dados (Primeiras Linhas) ---")
print(df_vendas.head())

# Conversão da coluna de data para o formato datetime
df_vendas['data_venda'] = pd.to_datetime(df_vendas['data_venda'])

# Passo 3: Análise dos dados (Insights)
print("\n--- Relatório de Análise de Vendas ---")
total_vendas = df_vendas['valor_venda'].sum()
media_vendas = df_vendas['valor_venda'].mean()
vendas_por_categoria = df_vendas.groupby('categoria')['valor_venda'].sum()

print(f"Faturamento Total: R$ {total_vendas:.2f}")
print(f"Valor Médio por Venda: R$ {media_vendas:.2f}")
print("\nVendas Totais por Categoria:")
print(vendas_por_categoria)

# Passo 4: Visualização dos dados com Matplotlib e Seaborn
plt.figure(figsize=(10, 6))

# Gráfico de barras usando Seaborn para faturamento por categoria
ax = sns.barplot(
    x=vendas_por_categoria.index,
    y=vendas_por_categoria.values,
    palette="Blues_d",
    hue=vendas_por_categoria.index,
    legend=False
)

plt.title("Faturamento Total por Categoria de Produto", fontsize=14, fontweight='bold')
plt.xlabel("Categoria", fontsize=12)
plt.ylabel("Valor Total de Vendas (R$)", fontsize=12)
plt.xticks(rotation=0)

# Exibindo os valores nas barras
for p in ax.patches:
    ax.annotate(f"R$ {p.get_height():.2f}",
                (p.get_x() + p.get_width() / 2., p.get_height()),
                ha='center', va='center',
                xytext=(0, 8),
                textcoords='offset points')

plt.tight_layout()
plt.show()

# Fechando a conexão com o banco de dados
conexao.close()
