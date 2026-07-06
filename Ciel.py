def safe_input(tipo, input_gate=""):
    while True:
        try:
            return tipo(input(input_gate))
        except ValueError:
            print("Erro: o valor inserido não é válido.")
        except EOFError:
            print("Erro: nenhuma entrada reconhecida")
        except KeyboardInterrupt:
            print("Erro: entrada cancelada pelo usuário")
        except Exception as erro:
            print(f"Ocorreu um erro inesperado: {erro}")

lista = []

def mostrar(lista):
    for n, item in enumerate(lista, start=1):
        print(n, item)

def create():
    print("CREATE -------------")
    while True:
        print('\nO que você gostaria de armazenar?\nDigite "voltar" para voltar.\n')
        x = safe_input(str, "> ")

        if x.lower() == "voltar":
            break

        lista.append(x)
        print("\nValor armazenado com sucesso.")
        mostrar(lista)

def read():
    print("READ -------------")
    while True:
        print(f"\nHá atualmente {len(lista)} itens na lista.")
        print("[1] Exibir em ordem de cadastro\n[2] Exibir em ordem alfabética\n[3] Exibir em ordem alfabética inversa\nInsira qualquer outra tecla para voltar.\n")
        x = safe_input(str, "> ")

        if x == "1":
            mostrar(lista)

        elif x == "2":
            mostrar(sorted(lista))

        elif x == "3":
            mostrar(sorted(lista, reverse=True))

        else:
            break

def update():
    if not lista:
        print("A lista está vazia.")
        return

    print("UPDATE -------------")
    while True:
        mostrar(lista)
        indice = safe_input(int, "Qual item deseja editar?\nPara sair, insira um número inválido.\n")-1
        
        if indice >= 0 and indice < len(lista):
            novo = safe_input(str, "Digite o novo valor: ")
            lista[indice] = novo
            print("Valor alterado com sucesso.")

        else:
            print("Valor inválido.")
            break

def delete():
    if not lista:
        print("A lista está vazia.")
        return

    print("DELETE -------------")
    while True:
        mostrar(lista)
        indice = safe_input(int, "Qual item deseja excluir?\nPara sair, insira um número inválido.\n")-1

        if indice >= 0 and indice < len (lista):
            lista.pop(indice)
            print(f"Item excluido com sucesso!\n\n")

        else:
            print("Valor inválido.")
            break

opcoes = {
    "C": create,
    "R": read,
    "U": update,
    "D": delete
}

def menu():
    print("\nCRUD -------------\n[C]        Create\n[R]        Read\n[U]        Update\n[D]        Delete\n")
    while True:
        opcao = input("Escolha a opção que deseja:\n").upper()
        if opcao in opcoes:
            print("\n")
            return opcao
        print("Por favor escolha uma opção válida.\n")

#-----------------------------------------------------------------------------------------------------------

while True:
    opcao = menu()
    opcoes[opcao]()
