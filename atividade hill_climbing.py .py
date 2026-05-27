import random

# 1. Gerar o array aleatório
tamanho = random.randint(15, 30)
terreno = [random.randint(0, 100) for _ in range(tamanho)]

# 2. Definir posição inicial aleatória
posicao_atual = random.randint(0, tamanho - 1)

print("=== HILL CLIMBING ===\n")
print("Terreno:", terreno)
print(f"Posição inicial: {posicao_atual}")
print(f"Valor inicial: {terreno[posicao_atual]}\n")

# 3. Implementação do Hill Climbing
passo = 1

while True:
    valor_atual = terreno[posicao_atual]

    # Verificar vizinhos
    esquerda = posicao_atual - 1 if posicao_atual > 0 else None
    direita = posicao_atual + 1 if posicao_atual < tamanho - 1 else None

    print(f"--- Passo {passo} ---")
    print(f"Posição atual: {posicao_atual}")
    print(f"Altitude atual: {valor_atual}")

    # Valores dos vizinhos
    valor_esquerda = terreno[esquerda] if esquerda is not None else -1
    valor_direita = terreno[direita] if direita is not None else -1

    print(f"Vizinho esquerda: {valor_esquerda if esquerda is not None else 'Não existe'}")
    print(f"Vizinho direita: {valor_direita if direita is not None else 'Não existe'}")

    # Decisão de movimento
    if valor_esquerda > valor_atual or valor_direita > valor_atual:

        # Escolhe o melhor vizinho
        if valor_esquerda > valor_direita:
            posicao_atual = esquerda
            print("Decisão: Subiu para a esquerda\n")

        else:
            posicao_atual = direita
            print("Decisão: Subiu para a direita\n")

    else:
        print("Decisão: Nenhum vizinho é maior.")
        print("Ótimo local encontrado!\n")
        break

    passo += 1

# 5. Comparação com o ótimo global
melhor_local = terreno[posicao_atual]
melhor_global = max(terreno)
indice_global = terreno.index(melhor_global)

print("=== RESULTADO FINAL ===")
print(f"Posição final do agente: {posicao_atual}")
print(f"Valor encontrado (ótimo local): {melhor_local}")

print(f"\nMelhor valor do array (ótimo global): {melhor_global}")
print(f"Posição do ótimo global: {indice_global}")

if melhor_local == melhor_global:
    print("\nO agente encontrou o ótimo global!")
else:
    print("\nO agente ficou preso em um ótimo local.")
