# Linguagem de Programação Python

Atividades práticas que fiz no primeiro semestre de Análise e Desenvolvimento de Sistemas na Anhanguera, na disciplina de Linguagem de Programação Python.

## Atividades

**Nota do aluno** (`nota-aluno/notas_aluno.py`)
Sistema simples de notas: cadastra as notas do aluno (com tratamento de erro se digitar algo inválido), calcula a média e diz se ele foi aprovado ou reprovado, com o corte em 7. No final mostra um relatório formatado.

**Biblioteca com Matplotlib** (`biblioteca-matplotlib/biblioteca.py`)
Sistema de gestão de biblioteca com menu interativo: cadastrar livro, listar, buscar pelo título e gerar um gráfico de barras com a quantidade de livros por gênero, usando a biblioteca Matplotlib. Os livros são objetos de uma classe `Livro`, guardados numa lista.

**Machine Learning com dataset Iris** (`machine-learning-iris/iris_ml.py`)
Rede neural com TensorFlow/Keras pra classificar as espécies de flores do dataset Iris, do scikit-learn. Tem a divisão entre treino e teste, normalização dos dados com StandardScaler, camadas com ativação ReLU e Softmax, e a avaliação da acurácia no final.

**Visualização de dados de vendas** (`visualizacao-dados-vendas/vendas.py`)
Análise de dados de vendas: os dados ficam num banco SQLite, são carregados com Pandas pra calcular faturamento total, ticket médio e desempenho por categoria de produto, e o resultado vira um gráfico de barras com Matplotlib e Seaborn.

Em cada pasta também tem o `relatorio.pdf` que entreguei na faculdade, com os prints do código funcionando e o resumo da lógica usada.
