def validar_senha(senha):
    if len (senha) < 8:
        return "A senha deve ter pelo menos 8 caracteres."
    if not any(c.isupper() for c in senha):
        return "A senha deve conter pelo menos uma letra maiuscula."
    if not any(c.isdigit() for c in senha):
        return "A senha deve conter pelo menos um numero."

    return "Senha valida!"

print("SUA SENHA DEVERA TER: ")
print("MINIMI 8 CARACTERES")
print("PELO MENOS 1 LETRA MAIUSCULA")
print("PELO MENOS 1 NUMERO\n")

senha = input("Digite uma senha para validar: ")
print(validar_senha(senha))
