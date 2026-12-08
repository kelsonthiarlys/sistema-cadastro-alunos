"""
Sistema de Cadastro de Alunos
Projeto Integrador - Analise e Desenvolvimento de Sistemas (Gran Faculdade)
Autor: Kelson Thiarlys

Programa de terminal para cadastrar, listar, buscar e remover alunos.
"""

alunos = []
proxima_matricula = 1


def ler_texto(mensagem):
    """Le um texto nao vazio digitado pelo usuario."""
    while True:
        valor = input(mensagem).strip()
        if valor:
            return valor
        print("  Campo obrigatorio. Tente novamente.")


def ler_idade():
    """Le uma idade valida (numero inteiro entre 1 e 120)."""
    while True:
        valor = input("Idade: ").strip()
        if valor.isdigit() and 1 <= int(valor) <= 120:
            return int(valor)
        print("  Idade invalida. Digite um numero entre 1 e 120.")


def cadastrar_aluno():
    global proxima_matricula
    print("\n--- Cadastrar aluno ---")
    nome = ler_texto("Nome: ")
    idade = ler_idade()
    curso = ler_texto("Curso: ")
    aluno = {
        "matricula": proxima_matricula,
        "nome": nome,
        "idade": idade,
        "curso": curso,
    }
    alunos.append(aluno)
    proxima_matricula += 1
    print(f"Aluno cadastrado com sucesso! Matricula: {aluno['matricula']}")


def mostrar_aluno(aluno):
    print(f"[{aluno['matricula']}] {aluno['nome']} | {aluno['idade']} anos | {aluno['curso']}")


def listar_alunos():
    print("\n--- Lista de alunos ---")
    if not alunos:
        print("Nenhum aluno cadastrado.")
        return
    for aluno in alunos:
        mostrar_aluno(aluno)
    print(f"Total: {len(alunos)} aluno(s)")


def buscar_aluno():
    print("\n--- Buscar aluno ---")
    termo = ler_texto("Digite o nome (ou parte dele): ").lower()
    encontrados = [a for a in alunos if termo in a["nome"].lower()]
    if not encontrados:
        print("Nenhum aluno encontrado.")
    for aluno in encontrados:
        mostrar_aluno(aluno)


def remover_aluno():
    print("\n--- Remover aluno ---")
    valor = ler_texto("Matricula do aluno: ")
    if not valor.isdigit():
        print("Matricula invalida.")
        return
    for aluno in alunos:
        if aluno["matricula"] == int(valor):
            alunos.remove(aluno)
            print(f"Aluno {aluno['nome']} removido.")
            return
    print("Matricula nao encontrada.")


def menu():
    opcoes = {
        "1": cadastrar_aluno,
        "2": listar_alunos,
        "3": buscar_aluno,
        "4": remover_aluno,
    }
    while True:
        print("\n===== SISTEMA DE CADASTRO DE ALUNOS =====")
        print("1 - Cadastrar aluno")
        print("2 - Listar alunos")
        print("3 - Buscar aluno por nome")
        print("4 - Remover aluno")
        print("0 - Sair")
        escolha = input("Escolha uma opcao: ").strip()
        if escolha == "0":
            print("Encerrando o sistema. Ate logo!")
            break
        acao = opcoes.get(escolha)
        if acao:
            acao()
        else:
            print("Opcao invalida. Tente novamente.")


if __name__ == "__main__":
    menu()
