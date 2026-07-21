# ------------------ NÓ ------------------
class No:
    def __init__(self, estado, pai=None, acao = None, custo_caminho=0):
        """
        estado: configuração atual do puzzle
        pai: nó anterior (usado para reconstruir o caminho)
        custo_caminho: custo acumulado até este nó
        """
        self.estado = estado
        self.pai = pai
        self.acao = acao
        self.custo_caminho = custo_caminho

    # ------------------ EXPANDIR ------------------
    def expandir(self, problema):
        """
        Gera todos os nós filhos a partir de um nó atual,
         aplicando todas as ações possíveis.
        """
        filhos = []

        for acao in problema.acoes(self.estado):
            novo_estado = problema.resultado(self.estado, acao)
            custo = self.custo_caminho + problema.custo_passo(self.estado, acao, novo_estado)

            filho = No(novo_estado, self, acao, custo)
            filhos.append(filho)

        return filhos