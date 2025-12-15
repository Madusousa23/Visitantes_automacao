
import datetime

ARQUIVO = "visitantes.txt"

# --------------------------------------
# Função para salvar visitante no arquivo
# --------------------------------------
def salvar_visitante(visitante):
    with open(ARQUIVO, "a", encoding="utf-8") as arquivo:
        arquivo.write(
            f"{visitante['nome']} | "
            f"{visitante['documento']} | "
            f"{visitante['horario']}\n"
        )

# --------------------------------------
# Cadastrar visitante
# --------------------------------------
def cadastrar_visitante():
    nome = input("Nome do visitante: ").strip().title()
    documento = input("Documento: ").strip().upper()
    horario = datetime.datetime.now().strftime("%d/%m/%Y %H:%M")

    visitante = {
        "nome": nome,
        "documento": documento,
        "horario": horario
    }

    salvar_visitante(visitante)
    print("\n✅ Visitante cadastrado com sucesso!\n")

# --------------------------------------
# Listar visitantes
# --------------------------------------
def listar_visitantes():
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
            print("\n📋 Lista de Visitantes:\n")
            for linha in arquivo:
                print(linha.strip())
    except FileNotFoundError:
        print("\n⚠️ Nenhum visitante cadastrado ainda.\n")

# --------------------------------------
# Buscar visitante pelo nome
# --------------------------------------
def buscar_visitante():
    nome_busca = input("Digite o nome para busca: ").strip().title()
    encontrado = False

    try:
        with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                if nome_busca in linha:
                    print(linha.strip())
                    encontrado = True

        if not encontrado:
            print("\n❌ Visitante não encontrado.\n")

    except FileNotFoundError:
        print("\n⚠️ Nenhum visitante cadastrado ainda.\n")

# --------------------------------------
# Menu principal
# --------------------------------------
def menu():
    while True:
        print("""
========= MENU =========
1 - Cadastrar visitante
2 - Listar visitantes
3 - Buscar visitante
4 - Sair
========================
""")
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_visitante()
        elif opcao == "2":
            listar_visitantes()
        elif opcao == "3":
            buscar_visitante()
        elif opcao == "4":
            print("\n👋 Encerrando o sistema...\n")
            break
        else:
            print("\n❌ Opção inválida.\n")


menu()
