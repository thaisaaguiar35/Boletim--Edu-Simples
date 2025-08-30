# Definição da classe Aluno (modelo de cada aluno do sistema)
class Aluno:
    # Construtor: executado quando criamos um novo aluno
    def __init__(self, matricula, nome, mae, sexo, n1, n2):
        self.matricula = matricula  # atributo matrícula
        self.nome = nome            # atributo nome do aluno
        self.mae = mae              # atributo nome da mãe
        self.sexo = sexo            # atributo sexo (M/F)
        self.n1 = n1                # primeira nota
        self.n2 = n2                # segunda nota

    # Método para calcular a média
    def media(self):
        return (self.n1 + self.n2) / 2

    # Método para determinar a situação do aluno44

    def situacao(self):
        m = self.media()  # chama a função média
        if m >= 7:
            return "Aprovado ✅"
        elif m >= 5:
            return "Recuperação ⚠️"
        else:
            return "Reprovado ❌"


# Lista que vai armazenar todos os alunos cadastrados
alunos = []


# ---------------- Funções principais ----------------

# Função para cadastrar um novo aluno
def cadastrar():
    try:
        matricula = input("Digite a matrícula do aluno: ").strip()   # lê matrícula
        nome = input("Digite o nome do aluno: ").strip()             # lê nome
        mae = input("Digite o nome da mãe do aluno: ").strip()       # lê nome da mãe
        sexo = input("Digite o sexo do aluno (M/F): ").strip().upper()  # lê sexo, deixando em maiúsculo
        n1 = float(input("Digite a primeira nota: "))  # lê nota 1
        n2 = float(input("Digite a segunda nota: "))   # lê nota 2

        # Verificação de campos obrigatórios
        if not matricula or not nome or not mae or sexo not in ["M", "F"]:
            print("Erro: dados inválidos. Preencha todos os campos corretamente.")
            return  # sai da função se os dados forem inválidos

        # Criação de um objeto da classe Aluno
        aluno = Aluno(matricula, nome, mae, sexo, n1, n2)

        # Adiciona o objeto aluno na lista
        alunos.append(aluno)

        # Mensagem de sucesso
        print(f"✅ Aluno {nome} cadastrado com sucesso!")

    except ValueError:
        # Caso as notas digitadas não sejam números
        print("Erro: as notas devem ser números válidos.")


# Função para alterar os dados de um aluno
def alterar():
    matricula = input("Digite a matrícula do aluno a ser alterado: ").strip()  # lê matrícula
    for aluno in alunos:  # percorre a lista de alunos
        if aluno.matricula == matricula:  # verifica se encontrou
            try:
                aluno.nome = input("Digite o novo nome do aluno: ").strip()  # altera nome
                aluno.mae = input("Digite o nome da mãe do aluno: ").strip()  # altera nome da mãe
                aluno.sexo = input("Digite o sexo do aluno (M/F): ").strip().upper()  # altera sexo
                aluno.n1 = float(input("Digite a nova primeira nota: "))  # altera nota 1
                aluno.n2 = float(input("Digite a nova segunda nota: "))   # altera nota 2
                print("✅ Dados alterados com sucesso!")
            except ValueError:
                print("Erro: notas devem ser números válidos.")
            return  # encerra a função após alteração
    print("❌ Aluno não encontrado.")  # se não achar matrícula


# Função para excluir um aluno
def excluir():
    matricula = input("Digite a matrícula do aluno a ser excluído: ").strip()  # lê matrícula
    for aluno in alunos:  # percorre a lista
        if aluno.matricula == matricula:  # verifica se encontrou
            alunos.remove(aluno)  # remove aluno da lista
            print(f"✅ Aluno {aluno.nome} excluído com sucesso!")
            return
    print("❌ Aluno não encontrado.")  # se não encontrar


# Função para listar os alunos cadastrados
def listar():
    if not alunos:  # verifica se a lista está vazia
        print("Nenhum aluno cadastrado ainda.")
        return

    # Exibe cabeçalho
    print("\n--- Lista de Alunos ---")
    for aluno in alunos:  # percorre todos os alunos cadastrados
        print(f"Matrícula: {aluno.matricula} | Nome: {aluno.nome} | "
              f"Mãe: {aluno.mae} | Sexo: {aluno.sexo} | "
              f"N1: {aluno.n1:.1f} | N2: {aluno.n2:.1f} | "
              f"Média: {aluno.media():.1f} | Situação: {aluno.situacao()}")
    print("-----------------------\n")


# ---------------- Menu Principal ----------------

# Função que exibe o menu e controla o sistema
def menu():
    while True:  # loop infinito até escolher sair
        print("\n=== Boletim EduSimples ===")
        print("1. Cadastrar aluno")
        print("2. Alterar aluno")
        print("3. Excluir aluno")
        print("4. Listar alunos")
        print("5. Sair")

        try:
            opcao = int(input("Escolha uma opção: "))  # lê a escolha do usuário
            if opcao == 1:
                cadastrar()  # chama função cadastrar
            elif opcao == 2:
                alterar()    # chama função alterar
            elif opcao == 3:
                excluir()    # chama função excluir
            elif opcao == 4:
                listar()     # chama função listar
            elif opcao == 5:
                print("Saindo do sistema... Até logo!")
                break        # interrompe o loop e finaliza o programa
            else:
                print("Opção inválida. Tente novamente.")
        except ValueError:
            # se o usuário digitar algo que não é número
            print("Erro: digite um número válido.")


# ---------------- Execução ----------------

# Garante que o programa só roda se for executado diretamente
if __name__ == "__main__":
    menu()  # chama o menu principal
