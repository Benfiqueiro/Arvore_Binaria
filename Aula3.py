class No:
    def __init__(self, valor):
        self.valor = valor
        self.esquerda = None
        self.direita = None

def inserir(raiz,valor):
    if raiz is None:
        return No(valor)
    
    elif valor < raiz.valor:
        raiz.esquerda = inserir(raiz.esquerda, valor)
    
    else:
        raiz.direita = inserir(raiz.direita, valor)        
    return raiz

def mostrar_arvore(raiz, nivel=0):
    if raiz is not None:
        mostrar_arvore(raiz.direita, nivel + 1)
        print("  " * nivel + f"  {raiz.valor}")
        mostrar_arvore(raiz.esquerda, nivel + 1)
        
if __name__ == "__main__":
    raiz = None
    valores = [8,3,10,1,6,14,4,7,13]
    for v in valores:
        raiz = inserir(raiz, v)
        
    print("Percurso em order (valores ordenados):")
    mostrar_arvore(raiz)
