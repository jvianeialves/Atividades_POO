def menu():
    print("1. Adicionar aluno")
    print("2. Atualizar notas de um aluno")
    print("3. Remover aluno")
    print("4. Exibir todos os alunos e suas notas")
    print("5. Calcular e exibir a média das notas de cada aluno")
    print("6. Sair")

def adicionar_aluno(alunos):
    nome = input("Digite o nome do aluno: ")
    notas = []
    for _ in range(1, 5):
        nota = input(f"Digite a nota N{_}: ")
        notas.append(nota)
    alunos[nome] = notas
    print(f"Aluno {nome} adicionado com sucesso!")

def atualizar_notas(alunos):
    nome = input("Digite o nome do aluno: ")
    if nome in alunos:
        for _ in range(1, 5):
            nota = input(f"Digite a nova nota N{_} para {nome}: ")
            alunos[nome][i-1] = nota
        print(f"As notas de {nome} foram atualizadas!")
    else:
        print("Aluno não encontrado.")

def remover_aluno(alunos):
    nome = input("Digite o nome do aluno: ")
    if nome in alunos:
        del alunos[nome]
        print(f"Aluno {nome} removido com sucesso!")
    else:
        print("Aluno não encontrado.")

def exibir_alunos(alunos):
    if alunos:
        for nome, notas in alunos.items():
            print(f"{nome}: {notas}")
    else:
        print("Nenhum aluno cadastrado.")

def calcular_media(alunos):
    if alunos:
        for nome, notas in alunos.items():
            media = sum(notas) / len(notas)
            print(f"Média de {nome}: {media:}")
    else:
        print("Nenhum aluno cadastrado.")

def main():
    alunos = {
    "Ana": [8.5, 7.0, 9.2, 6.8],
    "Carlos": [5.5, 6.0, 7.5, 8.0],
    "Pedro Mariano": [4.8, 8.9, 7.0, 9.8],
    "Elys Regina": [6.0, 8.5, 8.0, 9.8],
    "Jose Vianei": [8.0, 8.7, 9.0, 9.8],
    "Mariana": [9.0, 8.5, 10.0, 9.8],
    "Lucas": [6.5, 7.2, 5.8, 6.9],
    "Fernanda": [7.8, 8.2, 7.0, 8.5]
}
    while True:
        menu()
        opcao = input("Escolha uma opção: ")
        
        if opcao == '1':
            adicionar_aluno(alunos)
        elif opcao == '2':
            atualizar_notas(alunos)
        elif opcao == '3':
            remover_aluno(alunos)
        elif opcao == '4':
            exibir_alunos(alunos)
        elif opcao == '5':
            calcular_media(alunos)
        elif opcao == '6':
            print("Saindo...")
            break
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    main()