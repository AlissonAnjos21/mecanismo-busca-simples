VALOR_N = 3

#-------------------------------------------------------
# Recebe uma string e computa seus ngramas
#-------------------------------------------------------
def computa_ngrama(texto:str, n:int):

    ngrama = []

    tamanho_texto = len(texto)
    for i in range(tamanho_texto): # De 0 ate tamanho_texto-1
        if((i+n) <= tamanho_texto): # Verifica se eh possivel avancar a janela
            ngrama.append(texto[i:i+n:]) # Seleciona a parte do texto correspondente ao espaco da janela

    # Retorne a lista de n-gramas processados
    return ngrama

#-------------------------------------------------------
# Recebe duas listas de ngramas e calcula o  
# coeficiente de Jaccard entre eles
#--------------------------------------------------------
def jaccard(ngrama1:list, ngrama2:list):

    ngrama1 = set(ngrama1)
    ngrama2 = set(ngrama2)

    cardinalidade_intersecao = len(ngrama1 & ngrama2)
    cardinalidade_uniao = len(ngrama1 | ngrama2)

    resultado = cardinalidade_intersecao / cardinalidade_uniao
    return resultado

#-------------------------------------------------------
# Calcula a similaridade entre duas strings usando o jaccard
#-------------------------------------------------------
def computa_similaridade(texto1:str, texto2:str):

    n = VALOR_N 
    ngrama1 = computa_ngrama(texto1, n)
    ngrama2 = computa_ngrama(texto2, n)

    return jaccard(ngrama1, ngrama2)


def main():
    
    from string import punctuation
    
    # Arquivo com lista de endereços
    # Lista de enderecos sem espacos no comeco e fim, completamente em minusculo e sem sinais de pontuacao
    lista_de_endereco = [endereco.strip().lower().translate(str.maketrans("", "", punctuation)) for endereco in open("enderecos.list")]

    # Base de dados 
    db = [(endereco, computa_ngrama(endereco, VALOR_N)) for endereco in lista_de_endereco] # Cria as tuplas (endereco, ngrama)
    
    endereco_input = ""
    while (endereco_input != "-1"):
        # Receba o input do usuário
        endereco_input = input("Digite um endereço... (ou digite -1 para encerrar) \n")
        
        # Inicia apenas se o usuario informar um novo endereco
        if(endereco_input != "-1"):
            endereco_input = endereco_input.strip().lower().translate(str.maketrans("", "", punctuation))
            ngrama_input = computa_ngrama(endereco_input, VALOR_N)

            resultado = ""
            maior_similaridade = -1
            # Computa a similaridade utilizando os ngramas pre-computados e atualiza sempre que encontra alguma maior que a atual
            for (endereco, ngrama_endereco) in db:
                similaridade = jaccard(ngrama_input, ngrama_endereco)

                if(maior_similaridade < similaridade):
                    maior_similaridade = similaridade
                    resultado = endereco
            
            print(resultado)
        
if __name__ == "__main__":
    main()
    
