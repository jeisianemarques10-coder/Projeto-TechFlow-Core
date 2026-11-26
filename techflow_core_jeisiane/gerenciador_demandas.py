
demandas = []


# CREATE - Cadastrar chamado
def cadastrar_chamado():
    print("\n--- CADASTRO DE CHAMADO ---")

    novo_id = int(input("Digite o ID do chamado: "))
    titulo = input("Digite o título: ").strip()
    solicitante = input("Digite o nome do solicitante: ").strip()
    prioridade = input("Digite a prioridade: ").strip()
    cep = input("Digite o CEP: ").strip()
    cidade = input("Digite a cidade: ").strip()
    status = input("Digite o status: ").strip()

    # Verificação de campos vazios
    if (titulo == "" or solicitante == "" or prioridade == ""
            or cep == "" or cidade == "" or status == ""):
        print("ERRO: Preencha todos os campos!")
        return

    chamado = {
        "id": novo_id,
        "titulo": titulo,
        "solicitante": solicitante,
        "prioridade": prioridade,
        "cep": cep,
        "cidade": cidade,
        "status": status
    }

    # Verificação de ID duplicado
    for chamado_existente in demandas:
        if chamado_existente["id"] == novo_id:
            print("ERRO: Já existe um chamado com esse ID!")
            return

    demandas.append(chamado)
    print("Chamado cadastrado com sucesso!")


# READ - Listar chamados
def listar_chamados():
    print("\n--- LISTA DE CHAMADOS ---")

    if len(demandas) == 0:
        print("Nenhum chamado cadastrado!")
        return

    for chamado in demandas:
        print("------------------------")
        print("ID:", chamado["id"])
        print("Título:", chamado["titulo"])
        print("Solicitante:", chamado["solicitante"])
        print("Prioridade:", chamado["prioridade"])
        print("CEP:", chamado["cep"])
        print("Cidade:", chamado["cidade"])
        print("Status:", chamado["status"])


# READ - Buscar chamado por ID
def buscar_chamado():
    print("\n--- BUSCAR CHAMADO ---")

    id_busca = int(input("Digite o ID do chamado: "))

    for chamado in demandas:
        if chamado["id"] == id_busca:
            print("\nChamado encontrado!")
            print("ID:", chamado["id"])
            print("Título:", chamado["titulo"])
            print("Solicitante:", chamado["solicitante"])
            print("Prioridade:", chamado["prioridade"])
            print("CEP:", chamado["cep"])
            print("Cidade:", chamado["cidade"])
            print("Status:", chamado["status"])
            return

    print("Chamado não encontrado!")


# UPDATE - Atualizar status
def atualizar_status():
    print("\n--- ATUALIZAR STATUS ---")

    id_busca = int(input("Digite o ID do chamado: "))

    for chamado in demandas:
        if chamado["id"] == id_busca:
            novo_status = input("Digite o novo status: ").strip()

            if novo_status == "":
                print("ERRO: O status não pode ficar vazio!")
                return

            chamado["status"] = novo_status
            print("Status atualizado com sucesso!")
            return

    print("Chamado não encontrado!")


# DELETE - Excluir chamado
def excluir_chamado():
    print("\n--- EXCLUIR CHAMADO ---")

    id_busca = int(input("Digite o ID do chamado que deseja excluir: "))

    for chamado in demandas:
        if chamado["id"] == id_busca:
            demandas.remove(chamado)
            print("Chamado excluído com sucesso!")
            return

    print("Chamado não encontrado!")


# Menu principal
def menu():
    while True:
        print("\n===== TECHFLOW CORE =====")
        print("1 - Cadastrar chamado")
        print("2 - Listar chamados")
        print("3 - Buscar chamado")
        print("4 - Atualizar status")
        print("5 - Excluir chamado")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_chamado()
        elif opcao == "2":
            listar_chamados()
        elif opcao == "3":
            buscar_chamado()
        elif opcao == "4":
            atualizar_status()
        elif opcao == "5":
            excluir_chamado()
        elif opcao == "0":
            print("Encerrando o TechFlow Core...")
            break
        else:
            print("Opção inválida! Tente novamente.")


if __name__ == "__main__":
    menu()

