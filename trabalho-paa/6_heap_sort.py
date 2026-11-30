import random
import time

def heap_sort(vetor):
    def refaz(esq, dir_idx, a):
        i = esq
        j = i * 2 + 1
        aux = a[i]
        while j <= dir_idx:
            if j < dir_idx and a[j] < a[j + 1]:
                j += 1
            if aux >= a[j]:
                break
            a[i] = a[j]
            i = j
            j = i * 2 + 1
        a[i] = aux

    n = len(vetor)
    esq = (n // 2) - 1
    while esq >= 0:
        refaz(esq, n - 1, vetor)
        esq -= 1

    dir_idx = n - 1
    while dir_idx > 0:
        vetor[0], vetor[dir_idx] = vetor[dir_idx], vetor[0]
        dir_idx -= 1
        refaz(0, dir_idx, vetor)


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

    heap_sort(dados)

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
