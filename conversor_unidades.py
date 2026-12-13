"""Conversor de unidades para engenharia mecânica.

Converte pressão, força, torque, potência e temperatura.
Para rodar: python conversor_unidades.py
"""

# Cada tabela guarda quantas unidades-base cabem em 1 unidade da chave.
# Exemplo: 1 bar = 100000 Pa, então "bar" vale 1e5 na tabela de pressão.

PRESSAO = {  # base: pascal (Pa)
    "Pa": 1.0,
    "kPa": 1e3,
    "MPa": 1e6,
    "bar": 1e5,
    "psi": 6894.757293168,
    "atm": 101325.0,
}

FORCA = {  # base: newton (N)
    "N": 1.0,
    "kN": 1e3,
    "kgf": 9.80665,
    "lbf": 4.4482216152605,
}

TORQUE = {  # base: newton-metro (N.m)
    "N.m": 1.0,
    "kgf.m": 9.80665,
    "lbf.ft": 1.3558179483314,
    "lbf.in": 0.1129848290276,
}

POTENCIA = {  # base: watt (W)
    "W": 1.0,
    "kW": 1e3,
    "hp": 745.69987158227,  # horsepower mecânico (o "hp" americano)
    "cv": 735.49875,        # cavalo-vapor métrico (o "cv" usado no Brasil)
    "BTU/h": 0.29307107,
}

TEMPERATURAS = ["C", "F", "K"]

# Categorias que usam o método de fator multiplicativo.
CATEGORIAS = {
    "Pressão": PRESSAO,
    "Força": FORCA,
    "Torque": TORQUE,
    "Potência": POTENCIA,
}

ZERO_ABSOLUTO_C = -273.15


def converter(valor, origem, destino, tabela):
    """Converte passando pela unidade-base: origem -> base -> destino."""
    valor_na_base = valor * tabela[origem]
    return valor_na_base / tabela[destino]


def para_celsius(valor, unidade):
    # Celsius é usado como ponto de passagem entre as três escalas.
    if unidade == "C":
        return valor
    if unidade == "F":
        return (valor - 32) * 5 / 9
    return valor + ZERO_ABSOLUTO_C  # Kelvin


def de_celsius(valor_c, unidade):
    if unidade == "C":
        return valor_c
    if unidade == "F":
        return valor_c * 9 / 5 + 32
    return valor_c - ZERO_ABSOLUTO_C  # Kelvin


def converter_temperatura(valor, origem, destino):
    return de_celsius(para_celsius(valor, origem), destino)


def formatar(numero):
    """Mostra o número sem zeros sobrando e usa notação científica nos extremos."""
    if numero == 0:
        return "0"
    if 1e-3 <= abs(numero) < 1e9:
        return f"{numero:.6f}".rstrip("0").rstrip(".")
    return f"{numero:.4e}"


def escolher_unidade(unidades):
    """Pede uma unidade até o usuário digitar uma válida (ignora maiúsculas)."""
    por_nome = {u.lower(): u for u in unidades}
    while True:
        texto = input("Unidade de origem: ").strip().lower()
        if texto in por_nome:
            return por_nome[texto]
        print("Unidade não reconhecida, tente de novo.")


def ler_valor():
    while True:
        texto = input("Valor: ").strip().replace(",", ".")
        try:
            return float(texto)
        except ValueError:
            print("Digite um número válido, por exemplo 12.5")


def escolher_categoria():
    nomes = list(CATEGORIAS) + ["Temperatura"]
    print("\nO que você quer converter?")
    for i, nome in enumerate(nomes, start=1):
        print(f"  {i}. {nome}")
    print("  0. Sair")

    while True:
        opcao = input("Opção: ").strip()
        if opcao == "0":
            return None
        if opcao.isdigit() and 1 <= int(opcao) <= len(nomes):
            return nomes[int(opcao) - 1]
        print("Opção inválida.")


def mostrar_resultados(valor, origem, resultados):
    print(f"\n{formatar(valor)} {origem} equivale a:\n")
    largura = max(len(unidade) for unidade in resultados)
    for unidade, resultado in resultados.items():
        print(f"  {unidade:<{largura}}  {formatar(resultado)}")


def rodar_categoria(nome):
    tabela = CATEGORIAS[nome]
    print(f"\nUnidades disponíveis: {', '.join(tabela)}")
    origem = escolher_unidade(tabela)
    valor = ler_valor()

    resultados = {
        unidade: converter(valor, origem, unidade, tabela)
        for unidade in tabela
        if unidade != origem
    }
    mostrar_resultados(valor, origem, resultados)


def rodar_temperatura():
    print(f"\nUnidades disponíveis: {', '.join(TEMPERATURAS)}")
    origem = escolher_unidade(TEMPERATURAS)

    while True:
        valor = ler_valor()
        # Nenhuma temperatura pode ficar abaixo do zero absoluto.
        if para_celsius(valor, origem) >= ZERO_ABSOLUTO_C:
            break
        print("Esse valor está abaixo do zero absoluto, tente outro.")

    resultados = {
        unidade: converter_temperatura(valor, origem, unidade)
        for unidade in TEMPERATURAS
        if unidade != origem
    }
    mostrar_resultados(valor, origem, resultados)


def main():
    print("Conversor de unidades para engenharia mecânica")

    while True:
        categoria = escolher_categoria()
        if categoria is None:
            print("Até a próxima!")
            break

        if categoria == "Temperatura":
            rodar_temperatura()
        else:
            rodar_categoria(categoria)


if __name__ == "__main__":
    main()
