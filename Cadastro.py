import random
import os


def main():
    os.system('cls')
    print(f"Senha gerada: {gerar_senha()}")

def gerar_senha():

    maiusculas = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    minusculas = 'abcdefghijklmnopqrstuvwxyz'
    numeros = '0123456789'
    especiais = '!@#$%&*'

    senha = [
        random.choice(maiusculas),
        random.choice(minusculas),
        random.choice(numeros),
        random.choice(especiais)
    ]

    todos_caracteres = maiusculas + minusculas + numeros + especiais
    senha.extend(random.choices(todos_caracteres, k=8)) # k - quantidade de elementos
    random.shuffle(senha)                               # embaralha
    return ''.join(senha)                               # vira string


if __name__ == '__main__':
    main()


'''             CONTEXTO
        Crie um programa que gere uma senha aleatória de 12 caracteres, 
        contendo pelo menos uma letra maiúscula, uma minúscula, um número e um caractere especial. 
        Exiba a senha gerada.
'''
'''             COMENTÁRIOS
        "random.choice()", é a função para escolher aleatoriamente um item de uma sequência.
        ".extend()", é a função para adicionar vários elementos de uma vez em uma lista, usando outra sequência (lista, tupla, string, etc.).
        ".shuffle()" é a função que embaralha lista.
        ".join()" é a função que junta lista em string.



        Diferença entre "random.choices" e "random.choice"!
        "random.choice", escolhe um único elemento de uma sequência.
        já o "random.choices", escolhe vários elementos de uma sequência.


'''