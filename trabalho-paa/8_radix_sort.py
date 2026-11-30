import random
import time

def radix_sort(vetor):
    if not vetor:
        return

    max_val = max(vetor)
    exp = 1

    while max_val // exp > 0:
        n = len(vetor)
        saida = [0] * n
        contagem = [0] * 10

        for i in range(n):
            indice = (vetor[i] // exp) % 10
            contagem[indice] += 1

        for i in range(1, 10):
            contagem[i] += contagem[i - 1]

        for i in range(n - 1, -1, -1):
            indice = (vetor[i] // exp) % 10
            saida[contagem[indice] - 1] = vetor[i]
            contagem[indice] -= 1

        for i in range(n):
            vetor[i] = saida[i]

        exp *= 10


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

    gabarito = sorted(dados)

    inicio = time.perf_counter()

    radix_sort(dados)

    fim = time.perf_counter()
    tempo_total = fim - inicio

    if dados != gabarito:
        print("Erro: o vetor não foi ordenado corretamente.")
        return

    print(
        f"\nEntrada: {tipo_entrada} | Tamanho: {tamanho} | Tempo: {tempo_total:.6f}s"
    )
    print("Status: Ordenado com sucesso!")


if __name__ == "__main__":
    main()
