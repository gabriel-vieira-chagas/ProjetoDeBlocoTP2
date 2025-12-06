from numba import njit
import time
import numpy as np

# A)
@njit(parallel=True)
def otimizacao_soma_quadrados(elementos):
    total = 0
    for val in elementos:
        total += val * val
    return total

def soma_convencional(vetor):
    acumulado = 0
    for item in vetor:
        acumulado += item ** 2
    return acumulado

# C, D)
tamanho_amostra = 10_000_000
array_teste = np.random.rand(tamanho_amostra)

t_inicio = time.time()
res_padrao = soma_convencional(array_teste)
duracao_padrao = time.time() - t_inicio

t_inicio = time.time()
res_numba = otimizacao_soma_quadrados(array_teste)
duracao_compile = time.time() - t_inicio

t_inicio = time.time()
res_numba = otimizacao_soma_quadrados(array_teste)
duracao_execucao = time.time() - t_inicio

print("-" * 30)
print(f"Execução Python Padrão:     {duracao_padrao:.4f}s")
print(f"Numba (Cold Start/Compil):  {duracao_compile:.4f}s")
print(f"Numba (Warm Start/Exec):    {duracao_execucao:.4f}s")
print("-" * 30)

print(f"Consistência dos resultados: {res_padrao == res_numba}")