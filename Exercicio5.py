# Letra A
class TreeNode:
    def __init__(self, dado):
        self.dado = dado
        self.esq = None
        self.dir = None

    def adicionar_no(self, novo_valor):
        if novo_valor < self.dado:
            if self.esq is None:
                self.esq = TreeNode(novo_valor)
            else:
                self.esq.adicionar_no(novo_valor)
        else:
            if self.dir is None:
                self.dir = TreeNode(novo_valor)
            else:
                self.dir.adicionar_no(novo_valor)

    def pesquisar_valor(self, alvo):
        if alvo == self.dado:
            return True

        if alvo < self.dado and self.esq is not None:
            return self.esq.pesquisar_valor(alvo)
        elif alvo > self.dado and self.dir is not None:
            return self.dir.pesquisar_valor(alvo)

        return False

    def percorrer_em_ordem(self):
        lista_aux = []
        if self.esq:
            lista_aux += self.esq.percorrer_em_ordem()

        lista_aux.append(self.dado)

        if self.dir:
            lista_aux += self.dir.percorrer_em_ordem()

        return lista_aux


# Letra B
def execucao_teste_arvore():
    print("-" * 30)
    print("TESTE: Árvore Binária de Busca")
    print("-" * 30)

    raiz = TreeNode(50)
    entrada_dados = [30, 70, 20, 40, 60, 80, 10, 25, 35, 45]

    for item in entrada_dados:
        raiz.adicionar_no(item)

    print(f"Estrutura Ordenada: {raiz.percorrer_em_ordem()}")

    alvos_teste = [25, 70, 100, 35]
    for t in alvos_teste:
        resultado = raiz.pesquisar_valor(t)
        status = "PRESENTE" if resultado else "AUSENTE"
        print(f" -> Buscando chave {t}: {status}")


def execucao_teste_lista():
    print("\n" + "-" * 30)
    print("TESTE: Lista Simplesmente Encadeada")
    print("-" * 30)

    minha_lista = ListaEncadeadaPersonalizada()
    entrada_dados = [50, 30, 70, 20, 40, 60, 80]

    for item in entrada_dados:
        minha_lista.append(item)

    print(f"Visualização: {minha_lista.visualizar()}")

    alvos_teste = [40, 90, 20, 100]
    for t in alvos_teste:
        resultado = minha_lista.existe_na_lista(t)
        status = "PRESENTE" if resultado else "AUSENTE"
        print(f" -> Buscando chave {t}: {status}")


# Letra C
class ListNode:
    def __init__(self, conteudo):
        self.conteudo = conteudo
        self.prox = None


class ListaEncadeadaPersonalizada:
    def __init__(self):
        self.inicio = None

    def append(self, novo_item):
        novo_elemento = ListNode(novo_item)

        if not self.inicio:
            self.inicio = novo_elemento
            return

        cursor = self.inicio
        while cursor.prox:
            cursor = cursor.prox

        cursor.prox = novo_elemento

    def existe_na_lista(self, chave_busca):
        no_atual = self.inicio
        while no_atual:
            if no_atual.conteudo == chave_busca:
                return True
            no_atual = no_atual.prox
        return False

    def visualizar(self):
        elementos = []
        temp = self.inicio
        while temp:
            elementos.append(str(temp.conteudo))
            temp = temp.prox
        return " >> ".join(elementos) + " >> FIM"


if __name__ == "__main__":
    execucao_teste_arvore()
    execucao_teste_lista()