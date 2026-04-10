import random

# Lista de perguntas com alternativas e respostas corretas
perguntas = [ 
{
        "pergunta": "1. Em uma máquina multinível, qual nível é responsável pela execução de instruções em linguagem Assembly?",
        "alternativas": {
            "a": "Nível de lógica digital",
            "b": "Nível de linguagem de alto nível",
            "c": "Nível da máquina convencional (também chamado de nível Assembly)",
            "d": "Nível do sistema operacional",
            "e": "Nível de linguagem de máquina"
        },
        "correta": "c"
    },
    {
        "pergunta": "2. Qual tecnologia permitiu a criação dos sistemas operacionais?",
        "alternativas": {
            "a": "Somente hardware",
            "b": "Intérpretes",
            "c": "Compiladores",
            "d": "Hardware + Software básico (como firmware e linguagens de montagem)",
            "e": "Drivers de dispositivos"
        },
        "correta": "d"
    },
    {
        "pergunta": "3. No nível de lógica digital, qual dos seguintes elementos é utilizado para armazenar informações de forma permanente?",
        "alternativas": {
            "a": "RAM",
            "b": "Registradores",
            "c": "Cache",
            "d": "HD",
            "e": "ROM (Read-Only Memory)"
        },
        "correta": "e"
    },
    {
        "pergunta": "4. Qual o conteúdo principal de um chip de CPU?",
        "alternativas": {
            "a": "Fonte de alimentação",
            "b": "Cooler e dissipador",
            "c": "Placa-mãe",
            "d": "Unidade de controle, unidade lógica e aritmética (ULA) e registradores",
            "e": "Memória secundária"
        },
        "correta": "d"
    },
    {
        "pergunta": "5. Qual é a principal função dos barramentos?",
        "alternativas": {
            "a": "Armazenar dados temporariamente",
            "b": "Executar programas",
            "c": "Fazer a comunicação entre os componentes do computador",
            "d": "Gerenciar o sistema operacional",
            "e": "Controlar o tempo de execução dos processos"
        },
        "correta": "c"
    },
    {
        "pergunta": "6. Qual barramento é mais usado em conexões de periféricos modernos?",
        "alternativas": {
            "a": "Barramento PCI",
            "b": "Barramento ISA",
            "c": "Barramento AGP",
            "d": "Barramento USB (Universal Serial Bus)",
            "e": "Barramento paralelo"
        },
        "correta": "d"
    },
    {
        "pergunta": "7. Qual é um exemplo de microprocessador moderno?",
        "alternativas": {
            "a": "Intel 4004",
            "b": "Pentium MMX",
            "c": "Intel Core i7",
            "d": "Motorola 68000",
            "e": "Zilog Z80"
        },
        "correta": "c"
    },
    {
        "pergunta": "8. O que define um sistema multitarefa?",
        "alternativas": {
            "a": "Capacidade de operar sem sistema operacional",
            "b": "Capacidade de rodar um processo por vez",
            "c": "Capacidade de acessar vários arquivos ao mesmo tempo",
            "d": "Capacidade de executar vários processos ao mesmo tempo",
            "e": "Capacidade de desligar automaticamente"
        },
        "correta": "d"
    },
    {
        "pergunta": "9. Para que são projetados os sistemas de tempo real?",
        "alternativas": {
            "a": "Economizar energia",
            "b": "Melhorar a interface gráfica",
            "c": "Garantir respostas dentro de um prazo definido, com confiabilidade",
            "d": "Minimizar o uso da memória",
            "e": "Aumentar a capacidade gráfica"
        },
        "correta": "c"
    },
    {
        "pergunta": "10. O que caracteriza um sistema distribuído?",
        "alternativas": {
            "a": "Um único computador com múltiplos processadores",
            "b": "Um sistema com vários usuários",
            "c": "Um sistema onde múltiplos computadores trabalham de forma integrada",
            "d": "Um servidor com muitos clientes",
            "e": "Um sistema de arquivos particionado"
        },
        "correta": "c"
    },
    {
        "pergunta": "11. No contexto de processos concorrentes, o que representa uma condição de corrida?",
        "alternativas": {
            "a": "Quando um processo bloqueia outro indefinidamente",
            "b": "Execução de processos sem sistema operacional",
            "c": "Situação em que dois ou mais processos acessam recursos compartilhados ao mesmo tempo, podendo gerar resultados indesejados",
            "d": "Processos que não utilizam memória",
            "e": "Processos que não usam CPU"
        },
        "correta": "c"
    },
    {
        "pergunta": "12. No gerenciamento de processos, para que são utilizados os semáforos?",
        "alternativas": {
            "a": "Gerar novos processos",
            "b": "Encerrar processos inativos",
            "c": "Controlar o acesso concorrente a recursos compartilhados (sincronização de processos)",
            "d": "Detectar processos zumbis",
            "e": "Aumentar a prioridade de processos"
        },
        "correta": "c"
    },
    {
        "pergunta": "13. Sobre a administração da CPU, o que é o processo de escalonamento?",
        "alternativas": {
            "a": "Aumento do clock da CPU",
            "b": "Distribuição de memória entre os processos",
            "c": "Decidir qual processo vai usar a CPU e por quanto tempo (gerenciamento da CPU)",
            "d": "Salvar arquivos temporários",
            "e": "Atribuir endereços de IP aos processos"
        },
        "correta": "c"
    },
    {
        "pergunta": "14. Em sistemas com múltiplos processadores, qual é o principal objetivo do escalonamento?",
        "alternativas": {
            "a": "Diminuir o uso de memória",
            "b": "Reduzir o consumo de energia",
            "c": "Distribuir a carga de trabalho entre os processadores para melhorar o desempenho",
            "d": "Evitar o uso da CPU",
            "e": "Gerar processos automaticamente"
        },
        "correta": "c"
    },
    {
        "pergunta": "15. No gerenciamento de memória, qual conceito descreve a movimentação de processos entre a memória principal e o disco?",
        "alternativas": {
            "a": "Swapping",
            "b": "Buffering",
            "c": "Caching",
            "d": "Empilhamento",
            "e": "Multiplexação"
        },
        "correta": "a"
    },
    {
        "pergunta": "16. A memória virtual é uma técnica que possibilita qual das opções a seguir?",
        "alternativas": {
            "a": "Diminuir a velocidade de acesso à memória",
            "b": "Remover a necessidade de disco rígido",
            "c": "Executar processos que excedem o tamanho da memória física disponível (simulação de mais memória)",
            "d": "Evitar o uso de CPU",
            "e": "Eliminar a necessidade de sistema operacional"
        },
        "correta": "c"
    },
    {
        "pergunta": "17. Em sistemas de arquivos, para que servem os diretórios?",
        "alternativas": {
            "a": "Aumentar a velocidade de leitura dos arquivos",
            "b": "Organizar e agrupar arquivos para facilitar o acesso e gerenciamento",
            "c": "Evitar o uso da memória RAM",
            "d": "Compactar arquivos automaticamente",
            "e": "Impedir acesso simultâneo"
        },
        "correta": "b"
    },
    {
        "pergunta": "18. Em relação aos métodos de acesso a arquivos, como se chama o acesso direto?",
        "alternativas": {
            "a": "Acesso direto",
            "b": "Acesso lógico",
            "c": "Acesso aleatório",
            "d": "Acesso ordenado",
            "e": "Acesso sequencial"
        },
        "correta": "c"
    },
    {
        "pergunta": "19. Qual é a principal consequência negativa da alocação contínua de arquivos?",
        "alternativas": {
            "a": "Fragmentação interna",
            "b": "Perda de dados",
            "c": "Fragmentação externa",
            "d": "Baixo desempenho da CPU",
            "e": "Desligamento inesperado"
        },
        "correta": "c"
    },
    {
        "pergunta": "20. No contexto da segurança de sistemas de arquivos, qual é o principal objetivo?",
        "alternativas": {
            "a": "Reduzir o tamanho dos arquivos",
            "b": "Compactar o sistema de arquivos",
            "c": "Garantir a integridade e o acesso autorizado aos dados armazenados",
            "d": "Aumentar a fragmentação de disco",
            "e": "Liberar memória"
        },
        "correta": "c"
    }
]

def realizar_prova():
    selecionadas = random.sample(perguntas, 10)
    acertos = 0

    for i, questao in enumerate(selecionadas, start=1):
        print(f"\nPergunta {i}: {questao['pergunta']}")
        for letra, texto in questao['alternativas'].items():
            print(f"  {letra}) {texto}")

        resposta = input("Sua resposta (a, b, c, d, e): ").lower()
        if resposta == questao['correta']:
            print("Correto!")
            acertos += 1
        else:
            letra_correta = questao['correta']
            print(f"Você errou, a resposta correta era {letra_correta}) {questao['alternativas'][letra_correta]}")

    print(f"\nResultado final: você acertou {acertos} de 10 questões.")
    if acertos >= 7:
        print("Você passou na prova!")
    else:
        print("Você reprovou na prova!")

# Menu principal
while True:
    print("\n===== MENU =====")
    print("1 - Iniciar prova")
    print("2 - Sair")
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        realizar_prova()
    elif opcao == "2":
        print("Encerrando o programa. Até logo!")
        break
    else:
        print("Opção inválida. Tente novamente.")
