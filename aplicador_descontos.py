descontos = {
    "DESCONTO10": 0.10,
    "DESCONTO20": 0.20,
    "SEM_DESCONTO": 0.00
}

# Entrada do usuário
preco = float(input("Informe o preço do produto:"))
cupom = str(input("Informe o cupom:"))


# TODO: Aplique o desconto se o cupom for válido:

if cupom in descontos:
    if preco >= 50:
        if cupom == "DESCONTO10":
            preco -= (preco * 0.10)
            print(f"{preco:.2f}")
        elif cupom == "DESCONTO20":
            preco -= (preco * 0.20)
            print(f"{preco:.2f}")
        elif cupom:
            print(f"{preco:.2f}")
        else:
            print()
    else:
        print()
else:
    print()