import random

def jogo_adivinhacao():
    """
    Jogo de adivinhação de números.
    O computador escolhe um número entre 1 e 100,
    e o jogador tem que adivinhar em no máximo 10 tentativas.
    """
    
    print("=" * 50)
    print("🎮 BEM-VINDO AO JOGO DE ADIVINHAÇÃO!")
    print("=" * 50)
    print("\nO computador escolheu um número entre 1 e 100.")
    print("Você tem 10 tentativas para adivinhar!\n")
    
    numero_secreto = random.randint(1, 100)
    tentativas = 10
    palpites = []
    pontos = 100
    
    while tentativas > 0:
        try:
            palpite = int(input(f"Tentativa {11 - tentativas}/10 - Digite seu palpite: "))
            
            # Validar entrada
            if palpite < 1 or palpite > 100:
                print("❌ Digite um número entre 1 e 100!\n")
                continue
            
            if palpite in palpites:
                print("⚠️  Você já tentou esse número!\n")
                continue
            
            palpites.append(palpite)
            tentativas -= 1
            pontos -= 5
            
            if palpite == numero_secreto:
                print("\n" + "=" * 50)
                print("🎉 PARABÉNS! VOCÊ ACERTOU!")
                print("=" * 50)
                print(f"O número era: {numero_secreto}")
                print(f"Você acertou em {11 - tentativas} tentativa(s)!")
                print(f"Seus palpites foram: {palpites}")
                print(f"Pontos conquistados: {max(pontos, 10)}")
                print("=" * 50 + "\n")
                return True
            
            elif palpite < numero_secreto:
                print(f"📈 O número secreto é MAIOR que {palpite}")
                print(f"Tentativas restantes: {tentativas}\n")
            
            else:
                print(f"📉 O número secreto é MENOR que {palpite}")
                print(f"Tentativas restantes: {tentativas}\n")
        
        except ValueError:
            print("❌ Entrada inválida! Digite um número inteiro.\n")
    
    # Fim do jogo
    print("\n" + "=" * 50)
    print("😞 FIM DO JOGO - VOCÊ PERDEU!")
    print("=" * 50)
    print(f"O número secreto era: {numero_secreto}")
    print(f"Seus palpites foram: {palpites}")
    print("=" * 50 + "\n")
    return False

def menu_principal():
    """Menu principal do jogo."""
    while True:
        print("\n" + "=" * 50)
        print("📋 MENU PRINCIPAL")
        print("=" * 50)
        print("1. Jogar")
        print("2. Instrções")
        print("3. Sair")
        print("=" * 50)
        
        opcao = input("Escolha uma opção (1-3): ").strip()
        
        if opcao == "1":
            jogo_adivinhacao()
            jogar_novamente = input("Quer jogar novamente? (S/N): ").strip().upper()
            if jogar_novamente != "S":
                print("\nObrigado por jogar! Até logo! 👋\n")
                break
        
        elif opcao == "2":
            print("\n" + "=" * 50)
            print("📖 INSTRUÇÕES")
            print("=" * 50)
            print("""
O computador escolhe um número secreto entre 1 e 100.
Você tem 10 tentativas para adivinhar qual é o número.

A cada palpite, o jogo indicará se o número secreto é:
  - MAIOR que seu palpite (📈)
  - MENOR que seu palpite (📉)

Use as dicas para estreitar as possibilidades e acertar
o número antes das tentativas acabarem!

Boa sorte! 🍀
            """)
            print("=" * 50)
        
        elif opcao == "3":
            print("\nObrigado por jogar! Até logo! 👋\n")
            break
        
        else:
            print("❌ Opção inválida! Digite 1, 2 ou 3.")

if __name__ == "__main__":
    menu_principal()
