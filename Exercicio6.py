import time

# Letra A
def fibonacci_recursivo(num):
    if num < 0:
        raise ValueError("A entrada não pode ser um número negativo.")

    if num == 0:
        return 0
    if num == 1:
        return 1

    return fibonacci_recursivo(num - 1) + fibonacci_recursivo(num - 2)

def exibir_analise_recursiva(indice):
    print(f"--- Análise de Execução: Fibonacci({indice}) ---")
    valor_calculado = fibonacci_recursivo(indice)
    print(f"Resultado obtido: {valor_calculado}")

    print(f"\nFluxo de execução para n={indice}:")
    if indice <= 1:
        print("-> Retorno imediato (atingiu o caso base).")
    else:
        print(f"-> Necessário bifurcar o cálculo em Fib({indice - 1}) e Fib({indice - 2})")
        print(f"-> O processo cria uma árvore de chamadas")
        print(f"-> Custo computacional estimado: ~{2 ** indice} operações.\n")


# Letra C
def fibonacci_dp(n):
    if n < 0:
        raise ValueError("O índice deve ser maior ou igual a zero.")

    if n <= 1:
        return n

    tabela = [0] * (n + 1)
    tabela[1] = 1

    for i in range(2, n + 1):
        tabela[i] = tabela[i - 1] + tabela[i - 2]

    return tabela[n]


# Letra D
def fibonacci_otimizado_espaco(alvo):
    if alvo <= 1:
        return alvo

    penultimo = 0
    ultimo = 1

    for _ in range(2, alvo + 1):
        soma = ultimo + penultimo
        penultimo = ultimo
        ultimo = soma

    return ultimo

def benchmark_algoritmos():
    bateria_testes = [5, 10, 15, 20, 25, 30, 35]

    print(f"{'N':<5} | {'Recursivo (s)':<15} | {'DP Array (s)':<15} | {'DP Otimizado (s)':<15}")
    print("-" * 60)

    for k in bateria_testes:
        if k <= 35:
            t0 = time.time()
            res_rec = fibonacci_recursivo(k)
            delta_rec = time.time() - t0
        else:
            delta_rec = -1
            res_rec = None

        t0 = time.time()
        res_dp = fibonacci_dp(k)
        delta_dp = time.time() - t0

        t0 = time.time()
        res_opt = fibonacci_otimizado_espaco(k)
        delta_opt = time.time() - t0

        tempo_rec_str = f"{delta_rec:.6f}" if delta_rec != -1 else "N/A"
        print(f"{k:<5} | {tempo_rec_str:<15} | {delta_dp:<15.6f} | {delta_opt:<15.6f}")

        if k <= 35:
            assert res_rec == res_dp == res_opt

if __name__ == "__main__":
    exibir_analise_recursiva(5)

    print("=== VERIFICAÇÃO DE INTEGRIDADE (0 a 9) ===")
    for val in range(10):
        print(f"Fib({val}) -> {fibonacci_dp(val)}")

    print("\n=== RODADA DE BENCHMARK (Letra D) ===")
    benchmark_algoritmos()

    print("\n=== TESTE DE ESTRESSE (Apenas Otimizado) ===")
    cargas_pesadas = [40, 50, 100]
    for carga in cargas_pesadas:
        inicio_op = time.time()
        resultado = fibonacci_otimizado_espaco(carga)
        duracao = time.time() - inicio_op
        print(f"Fib({carga}) = {resultado} | Tempo gasto: {duracao:.6f}s")