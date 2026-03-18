import numpy as np
import Busca_em_largura as bl
import Busca_em_profundidade as bp

if __name__ == "__main__":
    """ MODELAGEM DO PROBLEMA 8-Puzzle"""
# initializing a matriz
matriz = np.zeros((3, 3))

# initializing the pieces
pieces = np.array([0,1,2,3,4,5,6,7,8])

# shuffling the pieces
np.random.shuffle(pieces)

# preenchendo a matriz
for i in range(3):
    for j in range(3):
        matriz[i, j] = pieces[i * 3 + j]

# estado objetivo
estado_objetivo = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 0]])

# Teste da busca em largura
bl_instance = bl.busca_em_largura()
solucao_bl = bl_instance.busca(matriz, estado_objetivo)
if solucao_bl:
    print("Solução encontrada pela busca em largura:")
    bl_instance.print_solution(solucao_bl)
else:
    print("Nenhuma solução encontrada pela busca em largura.")

# Teste da busca em profundidade
bp_instance = bp.busca_em_profundidade()
solucao_bp = bp_instance.busca(matriz, estado_objetivo)
if solucao_bp:
    print("Solução encontrada pela busca em profundidade:")
    bp_instance.print_solution(solucao_bp)
else:
    print("Nenhuma solução encontrada pela busca em profundidade.")




