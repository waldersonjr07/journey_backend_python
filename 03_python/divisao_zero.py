entradas = ["100", "50", "zero", "0", "25"]

for item in entradas:
    try:
        conversao = int(item)
        div = 1000 / conversao
        print(f"1000/{item} = {div}")
    except ValueError:
        print(f"1000/{item}: inválido")
    except ZeroDivisionError:
        print(f"1000/{item}: divisão inválida, não existe divisão por 0")