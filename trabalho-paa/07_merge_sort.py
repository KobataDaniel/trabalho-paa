import random
import sys
import time


def merge_sort(arr):
    def intercala(v, esq, meio, dir_idx):
        a = v[esq : meio + 1]
        b = v[meio + 1 : dir_idx + 1]
        i = j = 0
        k = esq

        while i < len(a) and j < len(b):
            if a[i] <= b[j]:
                v[k] = a[i]
                i += 1
            else:
                v[k] = b[j]
                j += 1
            k += 1

        while i < len(a):
            v[k] = a[i]
            i += 1
            k += 1

        while j < len(b):
            v[k] = b[j]
            j += 1
            k += 1

    def _merge_sort(v, ini, fim):
        if ini < fim:
            meio = (ini + fim) // 2
            _merge_sort(v, ini, meio)
            _merge_sort(v, meio + 1, fim)
            intercala(v, ini, meio, fim)

    if len(arr) > 1:
        _merge_sort(arr, 0, len(arr) - 1)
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
    print(f"ALGORITMO: Merge Sort")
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
    resultado = merge_sort(lista)
    fim = time.perf_counter()

    assert resultado == esperado, "Erro: A lista não foi ordenada corretamente!"

    tempo_ms = (fim - inicio) * 1000
    print("=" * 55)
    print(f"Resultado (Merge Sort):")
    print(f"Tipo de lista     : {nome_lista}")
    print(f"Quantidade de itens: {tamanho}")
    print(f"Tempo de execução : {tempo_ms:.4f} ms ({tempo_ms / 1000:.6f} s)")
    print("=" * 55)


if __name__ == "__main__":
    executar_teste()
