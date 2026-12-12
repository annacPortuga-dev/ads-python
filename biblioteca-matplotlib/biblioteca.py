# Importar a biblioteca Matplotlib para gerar gráficos
import matplotlib.pyplot as plt

# Definir a classe Livro
class Livro:
    def __init__(self, titulo, autor, genero, quantidade):
        self.titulo = titulo
        self.autor = autor
        self.genero = genero
        self.quantidade = quantidade

# Inicializar a lista de livros
biblioteca = []

# Funções para gerenciar os livros

def cadastrar_livro():
    print("\n--- Cadastro de Novo Livro ---")
    titulo = input("Digite o título do livro: ")
    autor = input("Digite o autor do livro: ")
    genero = input("Digite o gênero do livro: ")
    while True:
        try:
            quantidade = int(input("Digite a quantidade disponível: "))
            break
        except ValueError:
            print("Por favor, digite um número inteiro válido para a quantidade.")

    novo_livro = Livro(titulo, autor, genero, quantidade)
    biblioteca.append(novo_livro)
    print(f"Livro '{titulo}' cadastrado com sucesso!")

def listar_livros():
    print("\n--- Lista de Livros Disponíveis ---")
    if not biblioteca:
        print("Nenhum livro cadastrado na biblioteca.")
        return
    for i, livro in enumerate(biblioteca, 1):
        print(f"{i}. Título: {livro.titulo} | Autor: {livro.autor} | Gênero: {livro.genero} | Qtd: {livro.quantidade}")

def buscar_livro():
    print("\n--- Buscar Livro por Título ---")
    if not biblioteca:
        print("Nenhum livro cadastrado para busca.")
        return
    termo = input("Digite o título (ou parte dele) que deseja buscar: ").lower()
    encontrados = [l for l in biblioteca if termo in l.titulo.lower()]
    if encontrados:
        print(f"\nEncontramos {len(encontrados)} livro(s):")
        for livro in encontrados:
            print(f"- Título: {livro.titulo}, Autor: {livro.autor}, Gênero: {livro.genero}, Qtd: {livro.quantidade}")
    else:
        print("Nenhum livro encontrado com esse título.")

# Função para gerar o gráfico com Matplotlib
def gerar_grafico_generos():
    if not biblioteca:
        print("\nNenhum livro cadastrado para gerar o gráfico.")
        return

    # Dicionário para somar a quantidade de livros por gênero
    dados_generos = {}
    for livro in biblioteca:
        genero = livro.genero.strip().capitalize()
        dados_generos[genero] = dados_generos.get(genero, 0) + livro.quantidade

    generos = list(dados_generos.keys())
    quantidades = list(dados_generos.values())

    # Criando o gráfico de barras
    plt.figure(figsize=(8, 5))
    plt.bar(generos, quantidades, color='skyblue')
    plt.xlabel('Gênero Literário')
    plt.ylabel('Quantidade de Livros')
    plt.title('Quantidade de Livros por Gênero')
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.show()

# Menu principal interativo
def main():
    while True:
        print("\n--- SISTEMA DE GESTÃO DE BIBLIOTECA ---")
        print("1. Cadastrar novo livro")
        print("2. Listar todos os livros")
        print("3. Buscar livro pelo título")
        print("4. Gerar gráfico de livros por gênero")
        print("5. Sair")

        opcao = input("Escolha uma opção (1-5): ")

        if opcao == '1':
            cadastrar_livro()
        elif opcao == '2':
            listar_livros()
        elif opcao == '3':
            buscar_livro()
        elif opcao == '4':
            # trecho cortado no print original
            pass
        elif opcao == '5':
            print("Saindo do sistema. Até logo!")
            break
        else:
            print("Opção inválida! Escolha um número de 1 a 5.")

if __name__ == "__main__":
    main()
