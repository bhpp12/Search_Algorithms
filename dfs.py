from auxiliares import No  

def busca_profundidade(problema):
    """
    Busca em profundidade (DFS):
    Explora um caminho até o fim antes de voltar.
    Usa pilha (LIFO).
    NÃO garante a melhor solução.
    """
    no = No(problema.inicial)

    if problema.e_objetivo(no.estado):
        return no, 0

    fronteira = [no]
    alcancados = {problema.inicial}

    nos_expandidos = 0

    while fronteira:
        no = fronteira.pop()
        nos_expandidos += 1

        for filho in no.expandir(problema):
            estado = filho.estado

            if problema.e_objetivo(estado):
                return filho, nos_expandidos

            if estado not in alcancados:
                alcancados.add(estado)
                fronteira.append(filho)

    return None, nos_expandidos