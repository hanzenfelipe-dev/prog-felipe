"""Lista B - ordenacao, dois indices e janela, contagem por chave.

NAO mude o nome deste arquivo nem a assinatura das funcoes.
Escreva sua solucao no lugar do 'pass'.

Nos exercicios de ordenacao, NAO use sorted() nem list.sort().
Onde o enunciado pede lista nova, preserve a lista recebida.
bubble_sort e selection_sort devolvem (lista_ordenada, comparacoes, trocas),
o mesmo contrato da aula05.
"""

# ---------- Bloco 1: ordenacao ----------

def passagem_bubble(lista):
    """Uma unica passagem completa da esquerda para a direita, trocando
    vizinhos fora de ordem. Devolve uma copia; nao altera a entrada."""
    nova_lista = lista.copy()

    for i in range(len(nova_lista) - 1):
        if nova_lista[i] > nova_lista[i + 1]:
            nova_lista[i], nova_lista[i + 1] = nova_lista[i + 1], nova_lista[i]

    return nova_lista


def bubble_sort(lista):
    """Bubble sort crescente, parando quando uma passagem nao faz troca.
    Devolve (lista_ordenada, comparacoes, trocas): conte toda comparacao
    entre vizinhos e somente as trocas que acontecerem."""
    nova_lista = lista.copy()
    comparacoes = 0
    trocas = 0

    for i in range(len(nova_lista)):
        trocou = False

        for j in range(len(nova_lista) - 1 - i):
            comparacoes += 1

            if nova_lista[j] > nova_lista[j + 1]:
                nova_lista[j], nova_lista[j + 1] = nova_lista[j + 1], nova_lista[j]
                trocas += 1
                trocou = True

        if not trocou:
            break

    return nova_lista, comparacoes, trocas


def selection_sort(lista):
    """Selection sort crescente. Devolve (lista_ordenada, comparacoes,
    trocas): conte cada comparacao entre candidatos e as trocas reais
    (nao conte a troca de um valor consigo mesmo)."""
    nova_lista = lista.copy()
    comparacoes = 0
    trocas = 0

    for i in range(len(nova_lista)):
        menor = i

        for j in range(i + 1, len(nova_lista)):
            comparacoes += 1

            if nova_lista[j] < nova_lista[menor]:
                menor = j

        if menor != i:
            nova_lista[i], nova_lista[menor] = nova_lista[menor], nova_lista[i]
            trocas += 1

    return nova_lista, comparacoes, trocas


def insertion_sort(lista):
    """Insira cada proximo valor na posicao certa do trecho ja ordenado.
    Devolve uma copia; nao altera a entrada."""
    nova_lista = lista.copy()

    for i in range(1, len(nova_lista)):
        atual = nova_lista[i]
        j = i - 1

        while j >= 0 and nova_lista[j] > atual:
            nova_lista[j + 1] = nova_lista[j]
            j -= 1

        nova_lista[j + 1] = atual

    return nova_lista


def quicksort(lista):
    """(Desafio) Quicksort recursivo, separando menores, iguais e maiores
    que o pivo. Devolve uma copia."""
    if len(lista) <= 1:
        return lista.copy()

    pivo = lista[len(lista) // 2]

    menores = []
    iguais = []
    maiores = []

    for numero in lista:
        if numero < pivo:
            menores.append(numero)
        elif numero == pivo:
            iguais.append(numero)
        else:
            maiores.append(numero)

    return quicksort(menores) + iguais + quicksort(maiores)


# ---------- Bloco 2: dois indices e janela ----------

def eh_palindromo(texto):
    """True se a sequencia for igual de tras para frente. Maiusculas e
    espacos contam."""
    esquerda = 0
    direita = len(texto) - 1

    while esquerda < direita:
        if texto[esquerda] != texto[direita]:
            return False

        esquerda += 1
        direita -= 1

    return True


def par_que_soma(lista, alvo):
    """Lista JA ORDENADA. Dois indices distintos cuja soma e alvo, ou
    (-1, -1). Use dois indices, sem laco dentro de laco."""
    esquerda = 0
    direita = len(lista) - 1

    while esquerda < direita:
        soma = lista[esquerda] + lista[direita]

        if soma == alvo:
            return esquerda, direita
        elif soma < alvo:
            esquerda += 1
        else:
            direita -= 1

    return -1, -1


def remove_repetidos_ordenada(lista):
    """Lista JA ORDENADA. Copia com uma ocorrencia de cada valor."""
    if len(lista) == 0:
        return []

    nova_lista = [lista[0]]

    for numero in lista[1:]:
        if numero != nova_lista[-1]:
            nova_lista.append(numero)

    return nova_lista


def soma_maxima_janela(lista, k):
    """Maior soma de um trecho consecutivo de tamanho k (1 <= k <= n).
    Atualize a janela sem somar tudo de novo."""
    soma = sum(lista[:k])
    maior = soma

    for i in range(k, len(lista)):
        soma = soma - lista[i - k] + lista[i]

        if soma > maior:
            maior = soma

    return maior


def conta_janelas_acima(lista, k, limite):
    """(Desafio) Quantas janelas consecutivas de tamanho k tem soma
    ESTRITAMENTE maior que limite. Atualize a soma em tempo constante."""
    soma = sum(lista[:k])
    contador = 0

    if soma > limite:
        contador += 1

    for i in range(k, len(lista)):
        soma = soma - lista[i - k] + lista[i]

        if soma > limite:
            contador += 1

    return contador


# ---------- Bloco 3: contagem por chave ----------

def conta_frequencias(lista):
    """Dicionario com a frequencia de cada valor."""
    frequencias = {}

    for numero in lista:
        if numero in frequencias:
            frequencias[numero] += 1
        else:
            frequencias[numero] = 1

    return frequencias


def mais_frequente(lista):
    """Valor mais frequente; em empate, o que apareceu primeiro.
    Lista nao vazia."""
    frequencias = conta_frequencias(lista)
    mais_comum = lista[0]

    for numero in lista:
        if frequencias[numero] > frequencias[mais_comum]:
            mais_comum = numero

    return mais_comum


def primeiro_unico(lista):
    """Primeiro valor que aparece uma unica vez, ou None. Use dicionario."""
    frequencias = conta_frequencias(lista)

    for numero in lista:
        if frequencias[numero] == 1:
            return numero

    return None
