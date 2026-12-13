# Jogo de damas simples no terminal. Você controla os dois lados.
# Brancas (b) começam embaixo, pretas (p) em cima. Damas viram B / P.
# Jogada: casa de origem e destino, ex: "c3 d4". Digite "sair" para encerrar.

COLUNAS = "abcdefgh"


def criar_tabuleiro():
    tab = [["." for _ in range(8)] for _ in range(8)]
    for l in range(8):
        for c in range(8):
            if (l + c) % 2 == 1:
                if l < 3:
                    tab[l][c] = "p"
                elif l > 4:
                    tab[l][c] = "b"
    return tab


def mostrar(tab):
    print()
    for l in range(8):
        print(8 - l, " ".join(tab[l]))
    print("  " + " ".join(COLUNAS))
    print()


def converter(casa):
    if len(casa) != 2 or casa[0] not in COLUNAS or casa[1] not in "12345678":
        return None
    return 8 - int(casa[1]), COLUNAS.index(casa[0])


def mover(tab, origem, destino, vez):
    (l1, c1), (l2, c2) = origem, destino
    peca = tab[l1][c1]
    if peca.lower() != vez:
        return "Escolha uma peça sua."
    if tab[l2][c2] != ".":
        return "A casa de destino está ocupada."

    dl, dc = l2 - l1, c2 - c1
    frente = -1 if vez == "b" else 1
    dama = peca.isupper()

    if abs(dl) != abs(dc) or abs(dl) not in (1, 2):
        return "Movimento inválido."
    if not dama and dl // abs(dl) != frente:
        return "Peça comum só anda para frente."

    if abs(dl) == 2:
        lm, cm = l1 + dl // 2, c1 + dc // 2
        meio = tab[lm][cm]
        if meio == "." or meio.lower() == vez:
            return "Só pode pular sobre peça adversária."
        tab[lm][cm] = "."

    tab[l2][c2] = peca
    tab[l1][c1] = "."

    if (vez == "b" and l2 == 0) or (vez == "p" and l2 == 7):
        tab[l2][c2] = peca.upper()
    return None


def contar(tab, vez):
    return sum(1 for linha in tab for p in linha if p.lower() == vez)


def main():
    tab = criar_tabuleiro()
    vez = "b"
    nomes = {"b": "Brancas", "p": "Pretas"}

    while True:
        mostrar(tab)
        jogada = input(f"{nomes[vez]} jogam (ex: c3 d4): ").strip().lower()
        if jogada == "sair":
            break

        partes = jogada.split()
        if len(partes) != 2 or not converter(partes[0]) or not converter(partes[1]):
            print("Formato inválido. Use algo como: c3 d4")
            continue

        erro = mover(tab, converter(partes[0]), converter(partes[1]), vez)
        if erro:
            print(erro)
            continue

        vez = "p" if vez == "b" else "b"
        if contar(tab, vez) == 0:
            mostrar(tab)
            print(f"Fim de jogo! {nomes['p' if vez == 'b' else 'b']} venceram!")
            break


main()
