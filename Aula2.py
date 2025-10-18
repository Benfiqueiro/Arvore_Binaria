
class No:
    def __init__(self, valor):
        self.valor = valor
        self.esquerda = None
        self.direita = None


def inserir(raiz, valor):
    if raiz is None:
        return No(valor)
    
    elif valor < raiz.valor:
        raiz.esquerda = inserir(raiz.esquerda, valor)
    
    else:
        raiz.direita = inserir(raiz.direita, valor)        
    return raiz

def em_ordem(raiz):
    if raiz is not None:
        em_ordem(raiz.esquerda)
        print(raiz.valor, end=" ")
        em_ordem(raiz.direita)
        
raiz = None

valores = [8,3,10,1,6,14,4,7,13]
for v in valores:
    raiz = inserir(raiz, v)
        
print("Percurso em order (valores ordenados):")
em_ordem(raiz)
