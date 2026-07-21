from bfs import busca_largura
from dfs import busca_profundidade
import sys
# ------------------ PROBLEMA ------------------
class EightPuzzle:
    def __init__(self, inicial, objetivo):
        self.inicial = inicial
        self.objetivo = objetivo

    def e_objetivo(self, estado):
        return estado == self.objetivo

    def acoes(self, estado):
        indice = estado.index(0)
        linha, coluna = divmod(indice, 3)

        acoes = []

        if linha > 0:
            acoes.append("CIMA")
        if linha < 2:
            acoes.append("BAIXO")
        if coluna > 0:
            acoes.append("ESQUERDA")
        if coluna < 2:
            acoes.append("DIREITA")

        return acoes

    def resultado(self, estado, acao):
        novo_estado = list(estado)
        indice = estado.index(0)

        if acao == "CIMA":
            troca = indice - 3
        elif acao == "BAIXO":
            troca = indice + 3
        elif acao == "ESQUERDA":
            troca = indice - 1
        elif acao == "DIREITA":
            troca = indice + 1

        novo_estado[indice], novo_estado[troca] = novo_estado[troca], novo_estado[indice]

        return tuple(novo_estado)

    def custo_passo(self, estado, acao, proximo_estado):
        return 1

# ------------------ PRINT ------------------
def imprimir_solucao(no, nos_expandidos, nome_algoritmo):
    caminho = []
    acoes = []

    while no:
        caminho.append(no.estado)
        acoes.append(no.acao)
        no = no.pai

    caminho.reverse()
    acoes.reverse()

    print(f"\n=== {nome_algoritmo} ===")
    print("Estado Inicial:")

    for i, estado in enumerate(caminho):
        if i == 0:
            print_tabuleiro(estado)
        else:
            print(f"\nPasso {i} ({acoes[i]}):")
            print_tabuleiro(estado)

    print("\nEstado Final")
    print(f"\nProfundidade: {len(caminho)-1}")
    print(f"Nós expandidos: {nos_expandidos}")


def print_tabuleiro(estado):
    print(estado[0:3])
    print(estado[3:6])
    print(estado[6:9])


# ------------------ MAIN ------------------
def main():
    if len(sys.argv) < 11:
        print("Digite: python/py puzzle8.py BFS/DFS 1 2 3 4 0 6 7 5 8")
        return

    tipo = sys.argv[1]
    inicial = tuple(map(int, sys.argv[2:]))

    objetivo = (1, 2, 3,
                4, 5, 6,
                7, 8, 0)

    problema = EightPuzzle(inicial, objetivo)

    if tipo == "BFS":
        solucao, nos = busca_largura(problema)
        imprimir_solucao(solucao, nos, "BFS")
    elif tipo == "DFS":
        solucao, nos = busca_profundidade(problema)
        imprimir_solucao(solucao, nos, "DFS")
    else:
        print("Escolha BFS ou DFS")


if __name__ == "__main__":
    main()