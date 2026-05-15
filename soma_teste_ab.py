import random
import time
import sys

sys.setrecursionlimit(20000)

def soma_recursiva(lista):
    if len(lista) == 0:
        return 0
    return lista[0] + soma_recursiva(lista[1:])

def soma_iterativa(lista):
    total = 0
    for n in lista:
        total += n
    return total

NUM_EXECUCOES = 200
TAMANHO_LISTA = 5000

print(f"{'Exec':>4} | {'Soma Rec':>10} | {'Tempo Rec (s)':>14} | {'Soma Iter':>10} | {'Tempo Iter (s)':>14} | {'Iguais?':>7}")
print("-" * 72)

tempos_rec = []
tempos_iter = []

for i in range(1, NUM_EXECUCOES + 1):
    dados = [random.randint(1, 100) for _ in range(TAMANHO_LISTA)]

    t0 = time.perf_counter()
    resultado_rec = soma_recursiva(dados)
    t1 = time.perf_counter()
    tempo_rec = t1 - t0

    t2 = time.perf_counter()
    resultado_iter = soma_iterativa(dados)
    t3 = time.perf_counter()
    tempo_iter = t3 - t2

    iguais = "Sim" if resultado_rec == resultado_iter else "NAO"
    tempos_rec.append(tempo_rec)
    tempos_iter.append(tempo_iter)

    print(f"{i:>4} | {resultado_rec:>10} | {tempo_rec:>14.6f} | {resultado_iter:>10} | {tempo_iter:>14.6f} | {iguais:>7}")

print("\n" + "=" * 72)
print(f"Tempo medio recursiva : {sum(tempos_rec)/len(tempos_rec):.6f} s")
print(f"Tempo medio iterativa : {sum(tempos_iter)/len(tempos_iter):.6f} s")
vencedor = "Recursiva" if sum(tempos_rec) < sum(tempos_iter) else "Iterativa"
print(f"Abordagem mais rapida : {vencedor}")
