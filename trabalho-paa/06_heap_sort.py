import random
import sys
import time


def heap_sort(arr):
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

    n = len(arr)
    esq = (n // 2) - 1
    while esq >= 0:
        refaz(esq, n - 1, arr)
        esq -= 1

    dir_idx = n - 1
    while dir_idx > 0:
        arr[0], arr[dir_idx] = arr[dir_idx], arr[0]
        dir_idx -= 1
        refaz(0, dir_idx, arr)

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
    print(f"ALGORITMO: Heap Sort")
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
    resultado = heap_sort(lista)
    fim = time.perf_counter()

    assert resultado == esperado, "Erro: A lista não foi ordenada corretamente!"

    tempo_ms = (fim - inicio) * 1000
    print("=" * 55)
    print(f"Resultado (Heap Sort):")
    print(f"Tipo de lista     : {nome_lista}")
    print(f"Quantidade de itens: {tamanho}")
    print(f"Tempo de execução : {tempo_ms:.4f} ms ({tempo_ms / 1000:.6f} s)")
    print("=" * 55)


if __name__ == "__main__":
    executar_teste()
