import numpy as np
""" Algoritmo de Busca em Profundidade"""

class busca_em_profundidade:
    def __init__(self):
        self.visited = set()
        self.stack = []

    def busca(self, estado_inicial, estado_objetivo):
        self.stack.append(estado_inicial)
        while self.stack:
            estado_atual = self.stack.pop()
            if np.array_equal(estado_atual, estado_objetivo):
                return estado_atual
            self.visited.add(tuple(estado_atual.flatten()))
            for vizinho in self.gerar_vizinhos(estado_atual):
                if tuple(vizinho.flatten()) not in self.visited:
                    self.stack.append(vizinho)
        return None
    def gerar_vizinhos(self, estado):
        vizinhos = []
        pos_zero = np.argwhere(estado == 0)[0]
        direcoes = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # cima, baixo, esquerda, direita
        for d in direcoes:
            nova_pos = pos_zero + d
            if 0 <= nova_pos[0] < 3 and 0 <= nova_pos[1] < 3:  # verifica limites
                novo_estado = estado.copy()
                novo_estado[pos_zero[0], pos_zero[1]], novo_estado[nova_pos[0], nova_pos[1]] = novo_estado[nova_pos[0], nova_pos[1]], novo_estado[pos_zero[0], pos_zero[1]]
                vizinhos.append(novo_estado)
                print(vizinhos)
        return vizinhos
