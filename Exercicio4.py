# Letra A
def calcular_fatorial(valor):
    if valor < 0:
        raise ValueError("Não é possível calcular fatorial de números negativos")
    elif valor == 0 or valor == 1:
        return 1
    else:
        return valor * calcular_fatorial(valor - 1)


# Letra B
def executar_testes():
    print("=== VERIFICAÇÃO DA FUNÇÃO FATORIAL ===")

    amostras = [0, 1, 2, 3, 4, 5, 6, 7, 8, 10]

    for item in amostras:
        total = calcular_fatorial(item)
        print(f"{item}! = {total}")

# Letra C
def fatorial_com_loop(numero):
    if numero < 0:
        raise ValueError("Entrada inválida: fatorial requer número não negativo")

    produto = 1
    for contador in range(1, numero + 1):
        produto *= contador
    return produto


# Letra D
def fibonacci(num):
    if num < 0:
        raise ValueError("Índice inválido para Fibonacci")
    elif num == 0:
        return 0
    elif num == 1:
        return 1
    else:
        return fibonacci(num - 1) + fibonacci(num - 2)


if __name__ == "__main__":
    executar_testes()

    print("\n========= COMPARATIVO: RECURSIVO vs LOOP =========")
    entrada = 10
    print(f"Resultado Recursivo ({entrada}): {calcular_fatorial(entrada)}")
    print(f"Resultado Iterativo ({entrada}): {fatorial_com_loop(entrada)}")

    print("\n========= SÉRIE DE FIBONACCI =========")
    for k in range(10):
        print(f"Fibonacci({k}) = {fibonacci(k)}")