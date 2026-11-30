import random
import time

def merge_sort(vetor):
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

    if len(vetor) > 1:
        _merge_sort(vetor, 0, len(vetor) - 1)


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

    merge_sort(dados)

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
