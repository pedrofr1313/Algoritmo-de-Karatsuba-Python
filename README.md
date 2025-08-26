# Projeto Karatsuba - Multiplicação Eficiente

O **Projeto Karatsuba** é uma implementação do algoritmo de Karatsuba desenvolvida para demonstrar uma técnica eficiente de multiplicação de números inteiros grandes. Este algoritmo, introduzido por Anatolii Karatsuba em 1960, melhora significativamente a complexidade temporal em comparação ao método tradicional de multiplicação.

## Algoritmo de Karatsuba

O algoritmo de Karatsuba é um método de multiplicação que utiliza a estratégia "dividir para conquistar" para reduzir o número de multiplicações necessárias. Enquanto a multiplicação tradicional requer O(n²) operações para números de n dígitos, o algoritmo de Karatsuba executa em O(n^log₂3) ≈ O(n^1.585), representando uma melhoria significativa para números grandes.

### Princípio do Algoritmo

Para multiplicar dois números x e y com n dígitos, o algoritmo:

1. **Divisão**: Divide cada número em duas partes de aproximadamente n/2 dígitos
   - x = a × 10^m + b
   - y = c × 10^m + d

2. **Conquista**: Realiza apenas 3 multiplicações recursivas (ao invés de 4):
   - z₀ = b × d (parte baixa)
   - z₁ = (a + b) × (c + d) (soma cruzada)
   - z₂ = a × c (parte alta)

3. **Combinação**: Reconstrói o resultado:
   - x × y = z₂ × 10^(2m) + (z₁ - z₂ - z₀) × 10^m + z₀

## Como Executar o Projeto

### Pré-requisitos
- Python 3.6 ou superior
- Nenhuma dependência externa necessária

### Passo 1: Clone o repositório
```bash
git clone <URL_DO_REPOSITORIO>
cd trabalho_individual_1_FPAA
```

### Passo 2: Execute o programa
```bash
python main.py
```

### Passo 3: Interaja com o programa
O programa executará automaticamente alguns casos de teste e depois permitirá que você insira seus próprios números para testar o algoritmo.

## Versão do Python

Este projeto foi desenvolvido e testado na versão **3.8+** do Python.

## Explicação do Código

### Arquivo: main.py

#### `karatsuba(x, y)`
- **Objetivo:** Implementa o algoritmo de Karatsuba para multiplicação eficiente
- **Parâmetros:**
  - `x (int)`: Primeiro número inteiro
  - `y (int)`: Segundo número inteiro
- **Retorno:** Produto de x e y
- **Lógica linha a linha:**
  - **Linhas 9-10:** Caso base - se os números são menores que 10, usa multiplicação tradicional
  - **Linhas 12-13:** Calcula o número de dígitos e o ponto de divisão (m)
  - **Linhas 16-17:** Divide os números em partes alta e baixa usando divmod()
  - **Linhas 19-22:** Realiza as três multiplicações recursivas do algoritmo
  - **Linha 25:** Reconstrói o resultado usando a fórmula de Karatsuba

#### `multiplicacao_tradicional(x, y)`
- **Objetivo:** Função de referência para validação dos resultados
- **Complexidade:** O(1) - usa o operador nativo do Python

#### `main()`
- **Objetivo:** Função principal que demonstra o funcionamento do algoritmo
- **Lógica:**
  - **Linhas 43-49:** Define casos de teste variados
  - **Linhas 51-60:** Executa testes automatizados comparando com multiplicação tradicional
  - **Linhas 62-73:** Permite teste interativo com entrada do usuário

## Relatório Técnico

### Análise da Complexidade Ciclomática

#### Representação do Fluxo de Controle
A função `karatsuba(x, y)` possui a seguinte estrutura de controle:

**Nós do Grafo:**
1. **Nó 1 (Entrada):** Início da função
2. **Nó 2 (Decisão):** `if x < 10 or y < 10`
3. **Nó 3 (Caso Base):** `return x * y`
4. **Nó 4 (Cálculos):** Divisão dos números e cálculos preparatórios
5. **Nó 5 (Recursões):** Chamadas recursivas z0, z1, z2
6. **Nó 6 (Saída):** Retorno do resultado final

**Arestas do Grafo:**
- E1: Nó 1 → Nó 2
- E2: Nó 2 → Nó 3 (condição verdadeira)
- E3: Nó 2 → Nó 4 (condição falsa)
- E4: Nó 3 → Nó 6
- E5: Nó 4 → Nó 5
- E6: Nó 5 → Nó 6

#### Cálculo da Complexidade Ciclomática
Usando a fórmula **M = E - N + 2P**, onde:
- **E = 6** (número de arestas)
- **N = 6** (número de nós)
- **P = 1** (um componente conexo)

**M = 6 - 6 + 2(1) = 2**

A complexidade ciclomática é **2**, indicando baixa complexidade estrutural e facilidade de teste.

### Análise da Complexidade Assintótica

#### Complexidade Temporal

**Recorrência do Algoritmo:**
- T(n) = 3T(n/2) + O(n)

Aplicando o Teorema Mestre:
- a = 3, b = 2, f(n) = O(n)
- log_b(a) = log₂(3) ≈ 1.585
- Como f(n) = O(n) e n^1.585 > n, temos o Caso 1

**Resultado:** T(n) = O(n^log₂3) ≈ **O(n^1.585)**

**Análise por Casos:**

1. **Melhor Caso:** O(n^1.585)
   - Ocorre para qualquer entrada, pois o algoritmo sempre divide os números pela metade

2. **Caso Médio:** O(n^1.585)
   - Comportamento consistente independente dos valores de entrada

3. **Pior Caso:** O(n^1.585)
   - Mesmo no pior cenário, a complexidade permanece a mesma

#### Complexidade Espacial

**Análise:**
- A cada nível de recursão, são criadas variáveis locais
- A profundidade máxima da recursão é O(log n)
- Cada chamada usa O(1) espaço adicional

**Resultado:** Complexidade espacial = **O(log n)**

### Comparação com Multiplicação Tradicional

| Aspecto | Tradicional | Karatsuba |
|---------|-------------|-----------|
| Complexidade Temporal | O(n²) | O(n^1.585) |
| Complexidade Espacial | O(1) | O(log n) |
| Eficiência para números grandes | Baixa | Alta |
| Simplicidade de implementação | Alta | Média |

### Vantagens e Desvantagens

**Vantagens:**
- Significativamente mais rápido para números grandes (>1000 dígitos)
- Base teórica sólida para algoritmos de multiplicação mais avançados
- Demonstra elegantemente o paradigma "dividir para conquistar"

**Desvantagens:**
- Overhead para números pequenos devido à recursão
- Maior complexidade de código
- Uso adicional de memória na pilha de recursão

## Saída da Execução

```
=== ALGORITMO DE KARATSUBA ===

Testando o algoritmo com diferentes casos:

Números: 1234 × 5678
Karatsuba: 7006652
Tradicional: 7006652
Resultado correto: True
--------------------------------------------------
Números: 12 × 34
Karatsuba: 408
Tradicional: 408
Resultado correto: True
--------------------------------------------------
...

=== TESTE INTERATIVO ===
Digite o primeiro número: 123456
Digite o segundo número: 789012

Resultado da multiplicação 123456 × 789012 = 97408265472
Verificação: 97408265472 (método tradicional)
```

## Documentação e Links Úteis

- [Algoritmo de Karatsuba - Wikipedia](https://en.wikipedia.org/wiki/Karatsuba_algorithm)
- [Análise de Algoritmos - Khan Academy](https://www.khanacademy.org/computing/computer-science/algorithms)
- [Divide and Conquer Algorithms](https://www.geeksforgeeks.org/divide-and-conquer/)

## Licença

Este projeto está licenciado sob a Licença MIT.