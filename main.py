#cadastro_pet teste de código v1.4.1 
from datetime import datetime
cadastro_pet = [] #esse serve como prateleira para as fichas

with open("cadastros_pets.txt", "r", encoding="utf-8") as input_file:
    conteudo = input_file.read()  #esse lê o conteudo       
    linhas = conteudo.splitlines()  #divide o conteúdo em linhas

ids = []  #essa lista vai armazenar os ids dos cadastros
for linha in linhas:
    if linha.startswith("id:"):
        partes = linha.split(":")
        numero = partes[1].strip()  #pega o número do id e remove espaços em branco
        id_pet = int(numero)
        ids.append(id_pet)  #adiciona o id à lista de ids   

if ids:  #verifica se a lista de ids não está vazia
    maior_id = max(ids)
else:
    maior_id = 0  #se a lista estiver vazia, o maior id é 0    

proximo_id = maior_id + 1

while True:
    print("Cadastro de pets")
    plano_pet = input("Digite o plano do pet: ").lower().strip()
    if plano_pet == "cat friendly":
        print("\nPlano pet: R$380,00")
    elif plano_pet == "dog friendly":
        print("\nPlano pet: R$480,00")
    elif plano_pet == "full pet":
        print("\nPlano pet: R$860,00")
    else:
        print("Plano inválido. Tente novamente.")
        continue    
    nome_tutor = input("\nDigite o nome do tutor: ")
    telefone_tutor = input("\nDigite o telefone do tutor: ")
    nome_pet = input("\nDigite o nome do pet: ")
    print("\nSelecione a espécie do pet:")
    print("1 - Cachorro")
    print("2 - Gato")

    opcao_especie = input("Digite a opção desejada: ")

    if opcao_especie == "1":
        especie_pet = "cachorro"
    elif opcao_especie == "2":
        especie_pet = "gato"
    else:
        print("Opção inválida! Tente novamente.")
        continue
    raça_pet = input("\nDigite a raça do pet: ")
    idade_pet = int(input("\nDigite a idade do pet: "))
    peso_pet = float(input("\nPeso em Kg: "))
    if peso_pet <= 4:
        print("\npet porte mini")
    elif peso_pet > 4 and peso_pet <= 10:
        print("\npet porte pequeno")
    elif peso_pet > 10 and peso_pet <= 16:
        print("\npet porte médio")
    elif peso_pet > 16 and peso_pet <= 20:
        print("\npet porte grande")
    else:
        print("\npet porte gigante")

    protocolos_vacina = {
        "dog friendly": {
            "V8": "",
            "Raiva": "",
            "Gripe": ""
        },
        "cat friendly": {
            "V4": "",
            "Raiva": "",
        },
        "full pet": {
            "V8": "",
            "Raiva": "",
            "Gripe": "",
            "V4": "",
            "Acompanhamento veterinário": "",
            "Dose de Nuxcell": "",
        },    
    }
    if idade_pet <= 1:
        protocolos_vacina["dog friendly"]["V8"] = "V8: 3 doses" 
        protocolos_vacina["dog friendly"]["Raiva"] = "Raiva: 1 dose"
        protocolos_vacina["dog friendly"]["Gripe"] = "Gripe: 1 dose"   
    else:
        protocolos_vacina["dog friendly"]["V8"] = "V8: 1 dose anual"
        protocolos_vacina["dog friendly"]["Raiva"] = "Raiva: 1 dose"
        protocolos_vacina["dog friendly"]["Gripe"] = "Gripe: 1 dose"
    if idade_pet <= 1:
        protocolos_vacina["cat friendly"]["V4"] = "V4: 3 doses"
        protocolos_vacina["cat friendly"]["Raiva"] = "Raiva: 1 dose"
    else:
        protocolos_vacina["cat friendly"]["V4"] = "V4: 1 dose anual"
        protocolos_vacina["cat friendly"]["Raiva"] = "Raiva: 1 dose"
    if  especie_pet.lower() == "cachorro": 
        protocolos_vacina["full pet"] = protocolos_vacina["dog friendly"].copy() #.copy() é usado para criar uma cópia do dicionário, evitando que alterações em um afetem o outro
    else:
        protocolos_vacina["full pet"] = protocolos_vacina["cat friendly"].copy()
    protocolos_vacina["full pet"]["Acompanhamento veterinário"] = "Acompanhamento veterinário: 1 vez por semana"
    protocolos_vacina["full pet"]["Dose de Nuxcell"] = "Dose de Nuxcell: 1 dose mensal"
    if plano_pet == "dog friendly": #para exibir os protocolos de vacinação de acordo com o plano escolhido
        protocolos_vacina = protocolos_vacina["dog friendly"]
    elif plano_pet == "cat friendly":
        protocolos_vacina = protocolos_vacina["cat friendly"]
    else:
        protocolos_vacina = protocolos_vacina["full pet"]    

    print("\nProtocolos de vacinação:")
    for vacina, doses in protocolos_vacina.items():
        print(f"{vacina}: {doses}")

    data_atual = datetime.now()
    data_formatada = data_atual.strftime("%d/%m/%Y %H:%M:%S")    

    cadastro_pet.append({
        "data_cadastro": data_formatada,
        "id": proximo_id,  #isso cria um id para cada cadastro
        "plano": plano_pet,
        "nome_tutor": nome_tutor,
        "telefone_tutor": telefone_tutor,
        "nome_pet": nome_pet,
        "especie": especie_pet,
        "raca": raça_pet,
        "idade": idade_pet,
        "peso": peso_pet,
        "protocolos_vacina": protocolos_vacina
    }) #isso cria um dicionairio dentro da lista
    ids.append(proximo_id)  #adiciona o id à lista de ids
    proximo_id += 1  #incrementa o próximo id para o próximo cadastro

    resposta = input("Deseja um novo cadastro? Sim ou Não: ").capitalize().strip() 
    if resposta == "Não":   
        break

print("cadastro : ")    

for lista_pet in enumerate(cadastro_pet, start=1): #esse faz a leitura da lista e mostra os dados do dicionário em ordem numerada
    print(f"{lista_pet[0]}\nData do cadastro: {lista_pet[1]['data_cadastro']}\n{lista_pet[1]['id']}\nNome do pet: {lista_pet[1]['nome_pet']}, \nNome do tutor: {lista_pet[1]['nome_tutor']}, \nTelefone do tutor: {lista_pet[1]['telefone_tutor']}, \nPlano: {lista_pet[1]['plano']}, \nEspécie: {lista_pet[1]['especie']}, \nRaça: {lista_pet[1]['raca']}, \nIdade: {lista_pet[1]['idade']}, \nPeso: {lista_pet[1]['peso']} kg")

with open("cadastros_pets.txt", "a", encoding="utf-8") as output_file:  #abre o arquivo para salvar os cadastros
    output_file.write("Cadastro de pets\n")
    output_file.write("=" * 50 + "\n")

#salva os dados em um arquivo de texto
    #com esse espaçamento ou indentação, o for fica dentro do with 
    for cadastro in cadastro_pet:
        output_file.write(f"data_cadastro: {cadastro['data_cadastro']}\n")
        output_file.write(f"id: {cadastro['id']}\n")
        output_file.write(f"Nome do pet: {cadastro['nome_pet']}\n")
        output_file.write(f"Nome do tutor: {cadastro['nome_tutor']}\n")
        output_file.write(f"Telefone do tutor: {cadastro['telefone_tutor']}\n")
        output_file.write(f"Plano: {cadastro['plano']}\n")
        output_file.write(f"Espécie: {cadastro['especie']}\n")
        output_file.write(f"Raça: {cadastro['raca']}\n")
        output_file.write(f"Idade: {cadastro['idade']}\n")
        output_file.write(f"Peso: {cadastro['peso']} kg\n")
        output_file.write("Protocolos de vacinação:\n")
        for vacina, doses in cadastro['protocolos_vacina'].items():
            output_file.write(f"{vacina}: {doses}\n")
        output_file.write("-" * 50 + "\n")

with open("cadastros_pets.txt", "r", encoding="utf-8") as input_file:  #abre o arquivo para ler os cadastros
    print("\nConteúdo do arquivo 'cadastros_pets.txt':\n")
    conteudo = input_file.read()        
    linhas = conteudo.splitlines()  #divide o conteúdo em linhas
    ids = []
    for linha in linhas:
        if linha.startswith("id:"):
            partes = linha.split(":")
            numero = partes[1].strip()  #pega o número do id e remove espaços em branco
            id_pet = int(numero)
            ids.append(id_pet)
    print(ids)        
    linhas = conteudo.split("id:")  #divide o conteúdo em linhas com base no separador "id:"
    print(linhas)
    id_pet = int(numero)
    print(numero)
    maior_id = max(int(cadastro['id']) for cadastro in cadastro_pet)  #encontra o maior id na lista de cadastros
    print(f"O maior ID é: {maior_id}")
print(conteudo)

print("Os dados foram salvos no arquivo 'cadastros_pets.txt' com sucesso.")

#primeira tentativa de aprimorar 03/12/2026
#segunda tentativa de aprimorar 05/12/2026
#terceira tentativa de aprimorar 07/12/2026
#quarta tentativa de aprimorar 08/12/2026
#quinta tentativa de aprimorar 09/12/2026
#sexta tentativa de aprimorar 10/12/2026
#sétima tentativa de aprimorar 11/12/2026
