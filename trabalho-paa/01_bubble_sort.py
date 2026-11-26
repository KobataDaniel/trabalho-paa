import random
import sys
import time


def bubble_sort(arr):
    n = len(arr)
    for i in range(n - 1, 0, -1):
        flipped = False
        for j in range(i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                flipped = True
        if not flipped:
            break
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
    print(f"ALGORITMO: Bubble Sort")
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
    resultado = bubble_sort(lista)
    fim = time.perf_counter()

    assert resultado == esperado, "Erro: A lista não foi ordenada corretamente!"

    tempo_ms = (fim - inicio) * 1000
    print("=" * 55)
    print(f"Resultado (Bubble Sort):")
    print(f"Tipo de lista     : {nome_lista}")
    print(f"Quantidade de itens: {tamanho}")
    print(f"Tempo de execução : {tempo_ms:.4f} ms ({tempo_ms / 1000:.6f} s)")
    print("=" * 55)


if __name__ == "__main__":
    executar_teste()
