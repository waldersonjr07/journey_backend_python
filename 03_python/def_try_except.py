def converte_para_int(texto):
    try:
        conversao = int(texto)
        return conversao
    except ValueError:
        return None

print(converte_para_int("19"))
print(converte_para_int("walde"))