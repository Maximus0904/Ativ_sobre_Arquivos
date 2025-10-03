#Exercício 1: Criando Seu Primeiro Arquivo
with open("meu_diario.txt", "w") as arquivo:
    arquivo.write("Hoje, 03 de outubro de 2025, elaborei uma atividade na aula de Introd. à Prog. sobre a criação de arquivos.\n")
print("Arquivo criado com sucesso!")

#Exercício 2: Lendo o Que Você Escreveu
try:
    with open("meu_diario.txt", "r") as arquivo:
         conteudo = arquivo.read()
         print("----- Conteúdo do Diário ------")
         print(conteudo)
except FileNotFoundError:
    print("O arquivo ainda não existe. Rode o ex. 1 primeiro.")

#Exercício 3: Adicionando Novos Pensamentos (Anexar)
with open(" meu_diario .txt ", "a") as arquivo:
    arquivo.write (" Estou aprendendo a manipular arquivos e e muito util.\n")
print(" Novo pensamento adicionado ao arquivo!")

#Exercício 4: Criando uma Lista de Tarefas
with open("tarefa.txt", "w") as arquivo:
     for i in range(3):
         pedido = print(f"Por favor, digite {i + 1} tarefas:")
         tarefa = input(f"Tarefa {i + 1} = ")
         arquivo.write(f"{tarefa}; \n")
print("Lista de tarefas foi salva no arquivo")

#Exercício 5: Exibindo a Lista de Tarefas Numerada
print("------------- Minhas Lista de Trafeas -----------------")
try:
    with open("tarefa.txt","r") as arquivo:
        numero_l = 1
        for tarefa in arquivo:
            print(f"{numero_l}. {tarefa.strip()}")
            numero_l += 1
except FileNotFoundError:
    print("Arquivo não encontrado. Rode o exercício 4 pimeiro.")
