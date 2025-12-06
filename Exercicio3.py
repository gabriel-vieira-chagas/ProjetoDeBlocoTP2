import random
import time
import sys

sys.setrecursionlimit(10**6)

# Letra A
def particionar(lista, inicio, fim):
    pivo = lista[fim]
    marcador = inicio - 1

    for cursor in range(inicio, fim):
        if lista[cursor] <= pivo:
            marcador += 1
            lista[marcador], lista[cursor] = lista[cursor], lista[marcador]

    lista[marcador + 1], lista[fim] = lista[fim], lista[marcador + 1]
    return marcador + 1

def ordenacao_rapida(dados):
    if len(dados) <= 1:
        return dados

    arr = dados.copy()

    pilha = [(0, len(arr) - 1)]

    while pilha:
        inicio, fim = pilha.pop()

        if inicio < fim:
            indice_pivo = particionar(arr, inicio, fim)

            pilha.append((inicio, indice_pivo - 1))
            pilha.append((indice_pivo + 1, fim))

    return arr


#Letra B
def selecao_rapida(lista, k_alvo):
    # Caso base
    if len(lista) == 1:
        return lista[0]

    pivo = random.choice(lista)

    menores = [x for x in lista if x < pivo]
    iguais = [x for x in lista if x == pivo]
    maiores = [x for x in lista if x > pivo]

    qtd_menores = len(menores)
    qtd_iguais = len(iguais)

    if k_alvo < qtd_menores:
        return selecao_rapida(menores, k_alvo)
    elif k_alvo < qtd_menores + qtd_iguais:
        return iguais[0]
    else:
        novo_indice = k_alvo - qtd_menores - qtd_iguais
        return selecao_rapida(maiores, novo_indice)

    # Letra C
def ler_dataset(nome_arquivo="outputTP1.txt"):
    try:
        with open(nome_arquivo, 'r', encoding='utf-8') as arquivo:
            return [l.strip() for l in arquivo if l.strip()]
    except FileNotFoundError:
        print(f"Aviso: O arquivo '{nome_arquivo}' não foi encontrado.")
        return []

def executar_analise():
    registros = ler_dataset()

    if not registros:
        return

    print(f"Dataset carregado com sucesso: {len(registros)} registros.")

    indice_k = 500

    t0 = time.time()
    resultado_select = selecao_rapida(registros, indice_k)
    duracao_select = time.time() - t0

    print(f"\n[QuickSelect] Elemento no índice {indice_k}: '{resultado_select}'")
    print(f"Tempo de execução: {duracao_select:.5f} segundos")

    t0 = time.time()
    lista_completa_ordenada = ordenacao_rapida(registros)
    resultado_sort = lista_completa_ordenada[indice_k]
    duracao_sort = time.time() - t0

    print(f"\n[QuickSort] Elemento no índice {indice_k}: '{resultado_sort}'")
    print(f"Tempo de execução: {duracao_sort:.5f} segundos")

    check_validade = (resultado_select == resultado_sort)
    print(f"\nValidação: Os resultados conferem? {'SIM' if check_validade else 'NÃO'}")

    if duracao_select > 0:
        aceleracao = duracao_sort / duracao_select
        print(f"Performance: O QuickSelect foi {aceleracao:.2f} vezes mais rápido.")

    print("\n" + "="*50)
    print("ANÁLISE DE COMPLEXIDADE E USO (LETRA C)")
    print("="*50)
    print(">>QuickSort:")
    print("Tempo: Médio O(n log n) | Pior Caso O(n²)")
    print("Espaço: O(log n) devido à pilha de execução.")
    print("Uso: Ideal quando a ordenação completa é mandatória.")
    print("\n>> QuickSelect:")
    print("Tempo: Médio O(n) | Pior Caso O(n²)")
    print("Espaço: O(log n) na pilha de recursão.")
    print("Uso: Superior para encontrar estatísticas de ordem (medianas, k-ésimos)")
    print("pois evita processar partes irrelevantes da lista.")
    print("="*50)

if __name__ == "__main__":
    executar_analise()