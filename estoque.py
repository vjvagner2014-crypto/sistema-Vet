#estoque v1.1
from datetime import datetime
import calendar

estoque = []  #essa lista vai armazenar os itens do estoque

with open("estoque.txt", "r", encoding="utf-8") as input_file:
    conteudo = input_file.read()        
    linhas = conteudo.splitlines()  #divide o conteúdo em linhas

for linha in linhas:
    campos = linha.split(',')

    if len(campos) == 6:
        nome, quantidade, categoria, lote, validade, fornecedor = campos
        estoque_minimo = 0
 
    else:
        nome, quantidade, estoque_minimo, categoria, lote, validade, fornecedor = campos
        if estoque_minimo.strip().lower() == "não informado":
            estoque_minimo = 0
      
    estoque.append({
        "nome": nome,
        "quantidade": int(quantidade),
        "estoque_minimo": int(estoque_minimo),
        "categoria": categoria,
        "lote": lote,
        "validade": validade,
        "fornecedor": fornecedor
    })

for item in estoque:

    if item["quantidade"] <= item["estoque_minimo"]: #esse está aqui para verificar antes da validade não informada poderia causar erro 
        print(f"ATENÇÃO: {item['nome']}, lote {item['lote']} está abaixo ou no estoque mínimo!")

    if item["validade"].strip().lower() == "não informado":
        continue

    data_validade = datetime.strptime(item["validade"], "%m/%Y")
    ultimo_dia = calendar.monthrange(data_validade.year, data_validade.month)[1]
    data_validade = data_validade.replace(day=ultimo_dia)
    data_atual = datetime.now()
    if data_validade.date() < data_atual.date():
        print(f"ATENÇÃO: {item['nome']}, {item['lote']} está vencido!")
    elif (data_validade.date() - data_atual.date()).days <=30:
        print(f"ATENÇÃO: {item['nome']}, lote {item['lote']} está próximo do vencimento!")
        
while True:
    print("Controle de estoque")
    print("1 - Adicionar item ao estoque")
    print("2 - Remover item do estoque")
    print("3 - Listar itens em estoque")
    print("4 - Consultar histórico de movimentações")
    print("5 - Sair")

    opcao = input("Digite a opção desejada: ")

    if opcao == "1":
        nome_item = input("Digite o nome do item: ")
        quantidade_item = int(input("Digite a quantidade do item: "))
        estoque_minimo = int(input("Digite a quantidade mínima do estoque: "))
        categoria_item = input("Digite a categoria: ")
        lote_item = input("Digite o lote: ")
        validade_item = input("Digite a validade: ")
        fornecedor_item = input("Digite o fornecedor: ")

        item_encontrado = False

        if quantidade_item <= 0 or estoque_minimo < 0:
            print("Quantidade ou estoque mínimo inválida!")

        else:
            for item in estoque:
                if item["nome"] == nome_item and item["lote"] == lote_item:
                    item["quantidade"] += quantidade_item
                    item_encontrado = True

            if item_encontrado == False:
                estoque.append({
                    "nome": nome_item,
                    "quantidade": quantidade_item,
                    "estoque_minimo": estoque_minimo,
                    "categoria": categoria_item,
                    "lote": lote_item,
                    "validade": validade_item,
                    "fornecedor": fornecedor_item
                })

            print(f"Item '{nome_item}' adicionado ao estoque.")
            
            data_atual = datetime.now()
            data_formatada = data_atual.strftime("%d/%m/%Y %H:%M:%S")
            data_validade = datetime.strptime(validade_item, "%m/%Y")
            ultimo_dia = calendar.monthrange(data_validade.year, data_validade.month)[1]
            data_validade = data_validade.replace(day=ultimo_dia)

            data_atual = datetime.now()

            if data_validade.date() < data_atual.date():
                print("ATENÇÃO: produto vencido!")
            elif (data_validade.date() - data_atual.date()).days <=30:
                print("ATENÇÃO: Produto próximo do vencimento!")    

            with open("historico_estoque.txt", "a", encoding="utf-8") as historico:
                historico.write(f"ENTRADA,{nome_item},{quantidade_item},{categoria_item},{lote_item},{validade_item},{fornecedor_item},{data_formatada}\n")
    elif opcao == "2":
        nome_item = input("Digite o nome do item a ser removido: ")
        lote_item = input("Digite o lote do item: ")
        quantidade_remover = int(input("Quantas unidades deseja remover? ")) #o usuario escolhe a quantidade

        item_encontrado = False #com isso começamos supondo que o item não existe

        for item in estoque: #vai percorrer a lista
            if item["nome"] == nome_item and item["lote"] == lote_item:
                item_encontrado = True #e esse vai confirmar que o item existe

                if quantidade_remover <=0:
                    print("Digite uma quantidade válida maior que zero.")
                elif item["quantidade"] >= quantidade_remover: #aqui faz uma comparação com quantidade do estoque
                    item["quantidade"] -= quantidade_remover #nessa faz a retirada
                    
                    if item["quantidade"] <= item["estoque_minimo"]:
                        print(f"ATENÇÃO: {item['nome']}, lote {item['lote']} está abaixo ou no estoque mínimo!")
                    
                    data_atual = datetime.now()
                    data_formatada = data_atual.strftime("%d/%m/%Y %H:%M:%S")
                    
                    with open("historico_estoque.txt", "a", encoding="utf-8") as historico:
                        historico.write(f"SAIDA,{nome_item},{quantidade_remover},{item['categoria']},{item['lote']},{item['validade']},{item['fornecedor']},{data_formatada}\n")
                    print(f"Removidas {quantidade_remover} unidades de {nome_item} do lote {item['lote']}.")
                else:
                    print("Estoque insuficiente!")

        if item_encontrado == False:
            print("Produto não encontrado no estoque.")
            
    elif opcao == "3":
        # Aqui você pode listar os itens em estoque
        print("Itens em estoque:")
        for item in estoque:
            print(f"{item['nome']}: {item['quantidade']}: Mínimo: {item['estoque_minimo']}: {item['categoria']}: {item['lote']}: {item['validade']}: {item['fornecedor']}")
    
    elif opcao == "4":
        print("\n========= HISTÓRICO DE MOVIMENTAÇÕES ==========")

        with open("historico_estoque.txt", "r", encoding="utf-8") as historico:
            conteudo = historico.read()
            linhas = conteudo.splitlines()

            if linhas: 
                for linha in linhas:
                    campos = linha.split(",")
                    tipo = "Não informado"
                    nome = "Não informado"
                    quantidade = "Não informado"
                    categoria = "Não informado"
                    lote = "Não informado"
                    validade = "Não informado"
                    fornecedor = "Não informado"
                    data = "Não informado"
                    
                    if len(campos) == 8:
                        tipo, nome, quantidade, categoria, lote, validade, fornecedor, data = campos
                    elif len(campos) == 3:
                        tipo, nome, quantidade = campos
                    elif len(campos) == 4:
                        tipo, nome, quantidade, data = campos
                    else:
                        print("Formato de registro desconhecido:", linha)
                        continue

                    if tipo == "ENTRADA":
                        pass
                    

                    elif tipo == "SAIDA":
                        pass

                    else:
                        print("Movimentação desconhecida")

                    print(
                        f"[{tipo}] Produto: {nome} | "
                        f"Quantidade: {quantidade} | "
                        f"Categoria: {categoria} | "
                        f"Lote: {lote} | "
                        f"Validade: {validade} | "
                        f"Fornecedor: {fornecedor} | "
                        f"Data: {data}"
                    )

            else:
                print("Nenhuma movimentação registrada.")                

    elif opcao == "5":
        print("Saindo do controle de estoque.")
        break
    
    else:
        print("Opção inválida. Tente novamente.")

with open("estoque.txt", "w", encoding="utf-8") as output_file:
    for item in estoque:
        output_file.write(f"{item['nome']},{item['quantidade']},{item['estoque_minimo']},{item['categoria']},{item['lote']},{item['validade']},{item['fornecedor']}\n")    
print("Itens salvos no arquivo 'estoque.txt'.")

#primeira tentativa 11/12/2026
#segunda tentativa 14/12/2026
#terceira tentativa 15/12/2026
#quarta tentativa 16/12/2026