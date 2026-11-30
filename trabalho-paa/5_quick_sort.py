import random
import time

def quick_sort(vetor):
    def _quick_sort(a, lo, hi):
        i, j = lo, hi
        pivo = a[(lo + hi) // 2]

        while i <= j:
            while a[i] < pivo:
                i += 1
            while a[j] > pivo:
                j -= 1
            if i <= j:
                a[i], a[j] = a[j], a[i]
                i += 1
                j -= 1

        if lo < j:
            _quick_sort(a, lo, j)
        if i < hi:
            _quick_sort(a, i, hi)

    if len(vetor) > 1:
        _quick_sort(vetor, 0, len(vetor) - 1)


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

    quick_sort(dados)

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
