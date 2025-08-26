def karatsuba(x, y):
    """
    Implementação do algoritmo de Karatsuba para multiplicação eficiente de números inteiros.

    Args:
        x (int): Primeiro número inteiro
        y (int): Segundo número inteiro

    Returns:
        int: Produto de x e y
    """
    # Caso base: se os números são pequenos, usa multiplicação tradicional
    if x < 10 or y < 10:
        return x * y

    # Calcula o número de dígitos do maior número
    n = max(len(str(x)), len(str(y)))
    m = n // 2

    # Divide os números em duas partes
    # x = a * 10^m + b
    # y = c * 10^m + d
    high1, low1 = divmod(x, 10 ** m)
    high2, low2 = divmod(y, 10 ** m)

    # Três multiplicações recursivas (ao invés de quatro)
    z0 = karatsuba(low1, low2)  # b * d
    z1 = karatsuba((low1 + high1), (low2 + high2))  # (a + b) * (c + d)
    z2 = karatsuba(high1, high2)  # a * c

    # Calcula o resultado final
    # xy = z2 * 10^(2m) + (z1 - z2 - z0) * 10^m + z0
    return (z2 * 10 ** (2 * m)) + ((z1 - z2 - z0) * 10 ** m) + z0


def multiplicacao_tradicional(x, y):
    """
    Multiplicação tradicional para comparação de desempenho.

    Args:
        x (int): Primeiro número inteiro
        y (int): Segundo número inteiro

    Returns:
        int: Produto de x e y
    """
    return x * y


def main():
    """
    Função principal para testar o algoritmo de Karatsuba
    """
    print("=== ALGORITMO DE KARATSUBA ===\n")

    # Casos de teste
    casos_teste = [
        (1234, 5678),
        (12, 34),
        (123456, 789012),
        (999, 999),
        (1000, 2000)
    ]

    print("Testando o algoritmo com diferentes casos:\n")

    for x, y in casos_teste:
        resultado_karatsuba = karatsuba(x, y)
        resultado_tradicional = multiplicacao_tradicional(x, y)

        print(f"Números: {x} × {y}")
        print(f"Karatsuba: {resultado_karatsuba}")
        print(f"Tradicional: {resultado_tradicional}")
        print(f"Resultado correto: {resultado_karatsuba == resultado_tradicional}")
        print("-" * 50)

    # Teste interativo
    print("\n=== TESTE INTERATIVO ===")
    try:
        x = int(input("Digite o primeiro número: "))
        y = int(input("Digite o segundo número: "))

        resultado = karatsuba(x, y)
        print(f"\nResultado da multiplicação {x} × {y} = {resultado}")
        print(f"Verificação: {x * y} (método tradicional)")

    except ValueError:
        print("Por favor, digite apenas números inteiros válidos.")
    except Exception as e:
        print(f"Erro: {e}")


if __name__ == "__main__":
    main()