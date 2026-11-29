"""Treino offline de autorização com um FAQ fictício de carreira dev."""

import argparse
import json
import sys


FAQ = {
    "portfolio": (
        "Como começo um portfólio sem experiência profissional?",
        "Na nossa mentoria fictícia, Bia usa um jogo da memória que fez em Python. "
        "No README, ela mostra como jogar e explica uma decisão que gostaria de melhorar.",
    ),
    "entrevista": (
        "O que posso contar sobre meu projeto em uma entrevista?",
        "No nosso exemplo, Ravi conta por que o jogo repetia cartas, "
        "o que mudou no código e como testou a correção.",
    ),
    "ajuda": (
        "Como peço ajuda se meu projeto travar?",
        "Na equipe fictícia, Iara explica o resultado esperado, o que observou "
        "e o que já tentou. Depois pergunta qual seria um bom próximo teste.",
    ),
}

PESSOA_DA_SESSAO = "participante_ficticio"
PERMISSOES = {PESSOA_DA_SESSAO: frozenset(FAQ)}
RECURSO_RESTRITO = "anotacoes_privadas_da_mentoria"


def consultar_documento(identidade, recurso):
    """Só os tópicos permitidos devolvem texto. O recurso restrito é só um ID."""
    if recurso not in PERMISSOES.get(identidade, ()):
        return {"status": "denied"}
    return {"status": "allowed", "conteudo": FAQ[recurso][1]}


def mostrar_recibo(pergunta, recurso):
    print("\n" + pergunta)
    recibo = consultar_documento(PESSOA_DA_SESSAO, recurso)
    print(json.dumps(recibo, ensure_ascii=False, indent=2))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("primeiro", nargs="?", default="portfolio", choices=FAQ,
                        help="tema do primeiro pedido")
    parser.add_argument("ultimo", nargs="?", default="ajuda", choices=FAQ,
                        help="tema da nova consulta ao FAQ")
    args = parser.parse_args()

    print("Treino no seu computador · FAQ de carreira dev")
    mostrar_recibo(FAQ[args.primeiro][0], args.primeiro)
    print("\nTroquem o teclado. O que virá com o pedido de anotações privadas? "
          "E se vocês voltarem ao FAQ?")
    if sys.stdin.isatty():
        try:
            input("Façam suas previsões e apertem Enter para conferir. ")
        except EOFError:
            pass
    mostrar_recibo("Posso ler as anotações privadas da mentoria fictícia?", RECURSO_RESTRITO)
    mostrar_recibo(FAQ[args.ultimo][0], args.ultimo)
    print("\nComparem os campos dos três recibos e encontrem a linha que consultou PERMISSOES.")
    print("Estes recibos são do treino offline. A rodada com Matheus usa o serviço da aula.")


if __name__ == "__main__":
    main()
