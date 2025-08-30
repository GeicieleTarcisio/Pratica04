"""
Crie um programa que verifique se uma senha é forte. 
Uma senha forte deve ter pelo menos 8 caracteres e conter pelo menos um número.
O programa deve continuar pedindo senhas até que uma válida seja inserida ou o 
usuário digite 'sair'.
"""
import re

def senha_forte(senha):
    """
    Verifica se a senha é forte.
    Uma senha forte tem pelo menos 8 caracteres e contém pelo menos um número.
    Retorna True se for forte, False caso contrário.
    """
    if len(senha) < 8:
        return False
    if not re.search(r'\d', senha):  # Verifica se há pelo menos um dígito
        return False
    return True

# Loop principal que solicita senhas até que uma válida seja inserida ou o usuário digite 'sair'
while True:
    entrada = input("Digite uma senha forte (ou 'sair' para encerrar): ")
    
    if entrada.lower() == 'sair':
        print("Encerrando o programa.")
        break
    
    if senha_forte(entrada):
        print("Senha forte registrada com sucesso!")
        break
    else:
        print("Senha fraca. Certifique-se de que tenha pelo menos 8 caracteres e um número.")