# agenda.py
# Agenda de Contatos - Desafio Rocketseat (Introdução ao Python)
# Operações: adicionar, listar, editar, favoritar, listar favoritos e apagar

# Lista que guarda os contatos (cada contato é um dicionário)
contatos = []


def mostrar_menu():
    """Mostra o menu principal com as opções da aplicação."""
    print("\n===== AGENDA DE CONTATOS =====")
    print("1 - Adicionar contato")
    print("2 - Listar contatos")
    print("3 - Editar contato")
    print("4 - Marcar/desmarcar favorito")
    print("5 - Listar favoritos")
    print("6 - Apagar contato")
    print("0 - Sair")


def adicionar_contato():
    """Adiciona um novo contato (Nome, Telefone, Email, Favorito)."""
    print("\n--- Adicionar contato ---")
    nome = input("Nome: ").strip()
    telefone = input("Telefone: ").strip()
    email = input("Email: ").strip()
    fav = input("Marcar como favorito? (s/n): ").strip().lower()
    favorito = fav == "s"

    contato = {
        "nome": nome,
        "telefone": telefone,
        "email": email,
        "favorito": favorito
    }
    contatos.append(contato)
    print(f"Contato '{nome}' adicionado com sucesso!")


def listar_contatos():
    """Mostra todos os contatos cadastrados."""
    print("\n--- Lista de contatos ---")
    if not contatos:
        print("Ainda não há contatos cadastrados.")
        return

    for i, c in enumerate(contatos):
        marca = "[FAV]" if c["favorito"] else "     "
        print(f"{i + 1}. {marca} {c['nome']} | {c['telefone']} | {c['email']}")


def escolher_contato():
    """Mostra a lista e devolve o índice de um contato escolhido (ou None)."""
    if not contatos:
        print("Ainda não há contatos cadastrados.")
        return None

    listar_contatos()
    try:
        numero = int(input("Escolha o número do contato: "))
    except ValueError:
        print("Valor inválido.")
        return None

    if 1 <= numero <= len(contatos):
        return numero - 1
    else:
        print("Número fora da lista.")
        return None


def editar_contato():
    """Edita os dados de um contato existente."""
    print("\n--- Editar contato ---")
    indice = escolher_contato()
    if indice is None:
        return

    c = contatos[indice]
    print("Deixe em branco e carregue Enter para manter o valor atual.")

    novo_nome = input(f"Nome ({c['nome']}): ").strip()
    novo_tel = input(f"Telefone ({c['telefone']}): ").strip()
    novo_email = input(f"Email ({c['email']}): ").strip()

    if novo_nome:
        c["nome"] = novo_nome
    if novo_tel:
        c["telefone"] = novo_tel
    if novo_email:
        c["email"] = novo_email

    print("Contato atualizado com sucesso!")


def alternar_favorito():
    """Marca ou desmarca um contato como favorito."""
    print("\n--- Marcar/desmarcar favorito ---")
    indice = escolher_contato()
    if indice is None:
        return

    contatos[indice]["favorito"] = not contatos[indice]["favorito"]
    if contatos[indice]["favorito"]:
        print(f"'{contatos[indice]['nome']}' foi marcado como favorito!")
    else:
        print(f"'{contatos[indice]['nome']}' deixou de ser favorito.")


def listar_favoritos():
    """Mostra apenas os contatos marcados como favoritos."""
    print("\n--- Contatos favoritos ---")
    favoritos = [c for c in contatos if c["favorito"]]

    if not favoritos:
        print("Ainda não há contatos favoritos.")
        return

    for i, c in enumerate(favoritos):
        print(f"{i + 1}. [FAV] {c['nome']} | {c['telefone']} | {c['email']}")


def apagar_contato():
    """Apaga um contato da agenda."""
    print("\n--- Apagar contato ---")
    indice = escolher_contato()
    if indice is None:
        return

    removido = contatos.pop(indice)
    print(f"Contato '{removido['nome']}' apagado com sucesso!")


def main():
    """Função principal: mostra o menu e trata a escolha do utilizador."""
    while True:
        mostrar_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            adicionar_contato()
        elif opcao == "2":
            listar_contatos()
        elif opcao == "3":
            editar_contato()
        elif opcao == "4":
            alternar_favorito()
        elif opcao == "5":
            listar_favoritos()
        elif opcao == "6":
            apagar_contato()
        elif opcao == "0":
            print("A sair da agenda. Até logo!")
            break
        else:
            print("Opção inválida. Tente novamente.")


# Ponto de entrada do programa
if __name__ == "__main__":
    main()