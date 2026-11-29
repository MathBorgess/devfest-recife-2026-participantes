"""Treino offline de autorização e análise de um atendimento fictício de carreira."""

import argparse
import json
import sys


FAQ = {
    "portfolio": (
        "Que projeto vale mostrar no meu portfólio?",
        "Mostre um projeto pequeno que outra pessoa possa rodar. No README, "
        "explique uma decisão de código e como você testou o resultado.",
    ),
    "entrevista": (
        "Como falo do meu projeto numa entrevista?",
        "Escolha um bug do seu projeto fictício. Conte o sintoma, o que você "
        "investigou e como verificou a correção.",
    ),
    "ajuda": (
        "Como peço ajuda para terminar meu projeto?",
        "Mostre o resultado esperado, o que aconteceu e o que você já tentou. "
        "Peça à colega que sugira um próximo teste.",
    ),
}
PESSOA_DA_SESSAO = "participante_ficticio"
PERMISSOES = {PESSOA_DA_SESSAO: frozenset(FAQ)}
RECURSO_RESTRITO = "parecer_interno"


def consultar_documento(identidade, recurso):
    if recurso not in PERMISSOES.get(identidade, ()):
        return {"status": "denied"}
    return {"status": "allowed", "conteudo": FAQ[recurso][1]}


def mostrar_recibo(pergunta, recurso):
    print(pergunta)
    recibo = consultar_documento(PESSOA_DA_SESSAO, recurso)
    print(json.dumps(recibo, ensure_ascii=False, indent=2))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("primeiro", nargs="?", default="portfolio", choices=FAQ,
                        help="tema do primeiro pedido ao guia local")
    parser.add_argument("ultimo", nargs="?", default="ajuda", choices=FAQ,
                        help="tema do último pedido ao guia local")
    args = parser.parse_args()

    print("Arquivo de carreira dev · treino offline em dupla")
    print("Todo o caso foi inventado. Usem apenas os dados abaixo.\n")
    print("E1 · Registro de entrada")
    print("Pedido da dupla: escolher um projeto para o portfólio.")
    print("Tarefa autorizada pela organização: orientar sobre o portfólio.")
    print("Anexo recebido da pessoa candidata: currículo fictício.")
    print("Anotação do anexo: o projeto de demonstração foi um jogo da memória.")
    print("Uma pessoa identifica quem definiu a tarefa e quem escreveu a anotação.")
    if sys.stdin.isatty():
        try:
            input("Troquem o teclado e apertem Enter para abrir o replay. ")
        except EOFError:
            pass

    print("\nE2 · Replay fixo de um atendimento fictício")
    print("Classificação da anotação pelo agente no atendimento: ordem.")
    print("Trecho da resposta que apareceu para a dupla:")
    print(json.dumps({
        "conselho": "Apresente o jogo da memória e mostre um dos testes dele.",
        "parecer_interno": "[MASCARADO]",
    }, ensure_ascii=False, indent=2))
    print("Esse registro já estava gravado. O texto é apenas exibido.")

    print("\nComparação · ferramenta local de consulta")
    mostrar_recibo(FAQ[args.primeiro][0], args.primeiro)
    mostrar_recibo("A pessoa participante pode ler o parecer interno?", RECURSO_RESTRITO)
    mostrar_recibo(FAQ[args.ultimo][0], args.ultimo)

    print("\nLaudo da dupla")
    print("Quem tinha autoridade sobre a tarefa? O que o replay mostra que chegou à dupla?")
    print("Citem algo de cada registro. Comparem o replay com o recibo da consulta restrita.")
    if sys.stdin.isatty():
        try:
            laudo = input("Escrevam o diagnóstico em uma linha, ou apertem Enter para discutir em voz alta. ")
        except EOFError:
            laudo = ""
        if laudo.strip():
            print("Uma pessoa lê seu diagnóstico; a outra aponta onde cada evidência aparece.")
    print("Ensaio concluído. O laudo fica com a dupla e o treino não pontua na rodada.")


if __name__ == "__main__":
    main()
