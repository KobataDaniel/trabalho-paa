import random
import sys
import time

sys.setrecursionlimit(100000)

def quick_sort(arr):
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

    if len(arr) > 1:
        _quick_sort(arr, 0, len(arr) - 1)
    return arr


def gerar_lista(opcao, tamanho):
    if opcao == "1":
        return "Crescente", list(range(1, tamanho + 1))
    elif opcao == "2":
        return "Decrescente", list(range(tamanho, 0, -1))
    elif opcao == "3":
        lista = list(range(1, tamanho + 1))
        random.seed(42)
        random.shuffle(lista)
        return "Aleatória", lista
    else:
        raise ValueError("Opção inválida! Escolha 1, 2 ou 3.")


def executar_teste():
    print("=" * 55)
    print(f"ALGORITMO: Quick Sort")
    print("=" * 55)
    print("Escolha o tipo de lista para o teste:")
    print("1. Crescente")
    print("2. Decrescente")
    print("3. Aleatória")

    opcao = input("Opção (1/2/3): ").strip()
    if opcao not in ("1", "2", "3"):
        print("Erro: Opção inválida. Encerrando.")
        return

    try:
        tamanho = int(input("Digite a quantidade de itens da lista: ").strip())
        if tamanho <= 0:
            print("Erro: A quantidade deve ser maior que zero.")
            return
    except ValueError:
        print("Erro: Digite um número inteiro válido.")
        return

    nome_lista, lista = gerar_lista(opcao, tamanho)
    esperado = sorted(lista)

    print(f"\nOrdenando lista {nome_lista} com {tamanho} itens...")
    inicio = time.perf_counter()
    resultado = quick_sort(lista)
    fim = time.perf_counter()

    assert resultado == esperado, "Erro: A lista não foi ordenada corretamente!"

    tempo_ms = (fim - inicio) * 1000
    print("=" * 55)
    print(f"Resultado (Quick Sort):")
    print(f"Tipo de lista     : {nome_lista}")
    print(f"Quantidade de itens: {tamanho}")
    print(f"Tempo de execução : {tempo_ms:.4f} ms ({tempo_ms / 1000:.6f} s)")
    print("=" * 55)


if __name__ == "__main__":
    executar_teste()
