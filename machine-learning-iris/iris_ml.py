# Passo 1: Importar Bibliotecas e Carregar Dados
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense
from tensorflow.keras.utils import to_categorical

import pandas as pd
import numpy as np
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

# Carregar conjunto de dados Iris do scikit-learn
iris = load_iris()
X = iris.data
y = iris.target

# Converter os rótulos (y) em formato categórico (one-hot encoding) para a rede neural do TensorFlow
y_encoded = to_categorical(y)

# Passo 2: Pré-processamento dos Dados
# Dividir o conjunto de dados em treinamento (80%) e teste (20%)
X_train, X_test, y_train, y_test = train_test_split(X, y_encoded, test_size=0.2, random_state=42)

# Normalizar os dados (padronização das características para média 0 e desvio padrão 1)
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

print("Dados carregados e pré-processados com sucesso!")
print(f"Formato dos dados de treino: {X_train_scaled.shape}")

# Passo 3: Construir o Modelo (Rede Neural Simples)
model = Sequential([
    Dense(10, activation='relu', input_shape=(4,)),  # Camada oculta com 10 neurônios e 4 entradas (características da flor)
    Dense(8, activation='relu'),                     # Segunda camada oculta
    Dense(3, activation='softmax')                   # Camada de saída com 3 neurônios (uma para cada classe/espécie de flor)
])

# Compilar o modelo
model.compile(optimizer='adam',
              loss='categorical_crossentropy',
              metrics=['accuracy'])

# Passo 4: Treinar o Modelo
print("\nIniciando o treinamento do modelo...")
history = model.fit(X_train_scaled, y_train, epochs=50, batch_size=5, verbose=1)

# Passo 5: Avaliar o Modelo
print("\nAvaliando o modelo com os dados de teste:")
loss, accuracy = model.evaluate(X_test_scaled, y_test, verbose=0)
print(f"Acurácia do modelo no conjunto de teste: {accuracy * 100:.2f}%")

# Passo 6: Fazer Previsões com novos dados de exemplo
print("\n--- Fazendo Previsões ---")
# Criando uma amostra simulada de flor para predição
# (Exemplo com medidas de sépala e pétala)
novas_amostras = np.array([
    [5.1, 3.5, 1.4, 0.2],  # Esperado: Setosa
    [6.7, 3.0, 5.2, 2.3]   # Esperado: Virginica
])

# Normalizar as novas amostras usando o mesmo scaler treinado
novas_amostras_scaled = scaler.transform(novas_amostras)

# Realizar a predição
previsoes = model.predict(novas_amostras_scaled)
classes_previstas = np.argmax(previsoes, axis=1)

# Mapear os índices numéricos para os nomes reais das espécies
nomes_especies = iris.target_names
for i, classe_idx in enumerate(classes_previstas):
    print(f"Amostra {i+1} classificada como: {nomes_especies[classe_idx]} (Probabilidade máxima: {np.max(previsoes[i])*100:.2f}%)")
