from auxiliares import No
from collections import deque

def busca_largura(problema):
    """
    Busca em largura (BFS):
    Explora primeiro os nós mais rasos (nível por nível).
    Garante solução ótima para custos iguais.
    """
    no = No(problema.inicial)

    if problema.e_objetivo(no.estado):
        return no, 0

    fronteira = deque([no])
    alcancados = {problema.inicial}

    nos_expandidos = 0

    while fronteira:
        no = fronteira.popleft()
        nos_expandidos += 1

        for filho in no.expandir(problema):
            estado = filho.estado

            if problema.e_objetivo(estado):
                return filho, nos_expandidos

            if estado not in alcancados:
                alcancados.add(estado)
                fronteira.append(filho)

    return None, nos_expandidos