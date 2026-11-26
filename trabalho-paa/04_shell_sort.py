import random
import time


def shell_sort(vetor):
    n = len(vetor)
    h = 1

    # Sequência de Knuth (h = 3*h + 1)
    while (h * 3 + 1) < n:
        h = 3 * h + 1

    while h > 0:
        for i in range(h, n):
            aux = vetor[i]
            j = i

            while j >= h and vetor[j - h] > aux:
                vetor[j] = vetor[j - h]
                j -= h

            vetor[j] = aux

        h //= 3


def main():
    try:
        tamanho = int(input("Digite a quantidade de dados (ex: 5000): "))
        if tamanho <= 0:
            print("Erro: a quantidade deve ser maior que zero.")
            return
    except ValueError:
        print("Quantidade inválida! Digite apenas números inteiros.")
        return

    print("\nEscolha o tipo de entrada:")
    print("1 - Aleatório")
    print("2 - Crescente")
    print("3 - Decrescente")
    opcao = input("Opção (1, 2 ou 3): ").strip()

    # Semente fixa para garantir reprodutibilidade nos testes aleatórios
    random.seed(42)

    if opcao == "1":
        tipo_entrada = "Aleatório"
        dados = [random.randint(1, tamanho * 10) for _ in range(tamanho)]
    elif opcao == "2":
        tipo_entrada = "Crescente"
        dados = list(range(1, tamanho + 1))
    elif opcao == "3":
        tipo_entrada = "Decrescente"
        dados = list(range(tamanho, 0, -1))
    else:
        print("Opção inválida!")
        return

    # Gabarito gerado fora do cronômetro para validar a ordenação depois
    gabarito = sorted(dados)

    # Inicia o contador
    inicio = time.perf_counter()

    shell_sort(dados)

    # Finaliza o contador
    fim = time.perf_counter()
    tempo_total = fim - inicio

    # Validação da corretude
    if dados != gabarito:
        print("Erro: o vetor não foi ordenado corretamente.")
        return

    print(
        f"\nEntrada: {tipo_entrada} | Tamanho: {tamanho} | Tempo: {tempo_total:.6f}s"
    )
    print("Status: Ordenado com sucesso!")


if __name__ == "__main__":
    main()
