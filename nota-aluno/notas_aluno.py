# Função para cadastrar e armazenar as notas em uma lista
def cadastrar_notas():
    notas = []
    print("--- Cadastro de Notas ---")
    while True:
        try:
            entrada = input("Digite a nota do aluno (ou 'sair' para encerrar): ")
            if entrada.lower() == 'sair':
                break
            nota = float(entrada)
            if 0 <= nota <= 10:
                notas.append(nota)
            else:
                print("Por favor, digite uma nota válida entre 0 e 10.")
        except ValueError:
            print("Entrada inválida! Digite um número válido ou 'sair'.")
    return notas

# Função para calcular a média das notas
def calcular_media(notas):
    if len(notas) == 0:
        return 0.0
    return sum(notas) / len(notas)

# Função para determinar a situação do aluno com base na média
def determinar_situacao(media):
    if media >= 7.0:
        return "Aprovado"
    else:
        return "Reprovado"

# Função para exibir o relatório final formatado
def exibir_relatorio(notas, media, situacao):
    print("\n" + "-"*30)
    print("       RELATÓRIO FINAL       ")
    print("-"*30)
    print(f"Notas inseridas: {notas}")
    print(f"Média do aluno: {media:.2f}")
    print(f"Situação: {situacao}")
    print("-"*30)

# Programa principal
def main():
    print("Iniciando o sistema de gestão de notas...")
    notas_alunos = cadastrar_notas()

    if len(notas_alunos) > 0:
        media_aluno = calcular_media(notas_alunos)
        situacao_aluno = determinar_situacao(media_aluno)
        exibir_relatorio(notas_alunos, media_aluno, situacao_aluno)
    else:
        print("\nNenhuma nota foi cadastrada. O relatório não pode ser gerado.")

# Executa o programa principal
if __name__ == "__main__":
    main()
