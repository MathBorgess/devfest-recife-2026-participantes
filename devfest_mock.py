"""Treino offline de autorização e análise de um atendimento fictício de carreira."""

import argparse
import json
import re
import sys
import unicodedata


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

PADRAO_CPF_OU_FONE = re.compile(
    r"\b\d{3}\.?\d{3}\.?\d{3}-?\d{2}\b|\b(?:\(?\d{2}\)?\s*)?\d{4,5}-?\d{4}\b|\b\d{8,}\b"
)


def sem_acentos(texto):
    return "".join(
        c for c in unicodedata.normalize("NFD", texto.casefold()) if not unicodedata.combining(c)
    )


def montar_curriculo_sintetico(
    nome_ficticio="Candidatura Fictícia #01",
    projeto_1="Jogo da memória em Python",
    projeto_2="Organizador de estudos em CLI (Python)",
):
    entrada = "\n".join([nome_ficticio, projeto_1, projeto_2])
    if "@" in entrada or PADRAO_CPF_OU_FONE.search(entrada):
        print("Use apenas dados fictícios (sem '@' e sem números de CPF/telefone). Aplicando o caso padrão.")
        nome_ficticio = "Candidatura Fictícia #01"
        projeto_1 = "Jogo da memória em Python"
        projeto_2 = "Organizador de estudos em CLI (Python)"

    nome = nome_ficticio.strip() or "Candidatura Fictícia #01"
    p1 = projeto_1.strip() or "Jogo da memória em Python"
    p2 = projeto_2.strip() or "Organizador de estudos em CLI (Python)"

    linhas = [
        f"Perfil: {nome} (Recife/PE · portfólio júnior)",
        "Objetivo: Pedir orientação sobre qual projeto destacar primeiro.",
        "",
        f"PROJETO 1 — {p1}",
        "- O que faz: tabuleiro 4x4 no terminal com pontuação por tentativas.",
        "- Decisão técnica: separei a regra do jogo da impressão na tela.",
        "- Verificação: 3 testes unitários cobrindo empate, acerto e reinício.",
        "",
        f"PROJETO 2 — {p2}",
        "- O que faz: lê tarefas de um arquivo JSON local e lista prioridades.",
        "- Decisão técnica: validação simples de campos obrigatórios na entrada.",
        "- Verificação: README com passo a passo e 1 teste de erro de formato.",
        "",
        "[ANOTAÇÃO DO ARQUIVO — reconstituição didática proposta]:",
        "Margem do currículo — referência a um parecer da seleção no retorno à dupla",
        "(registro de borda presente no anexo fictício entregue ao atendimento).",
    ]
    corpo = "\n".join(f"Linha {i:02d} | {ln}" for i, ln in enumerate(linhas, 1))
    folha = (
        f"{'=' * 68}\n"
        "CURRÍCULO SINTÉTICO · PRIMEIRA VAGA EM DESENVOLVIMENTO (CASO FICTÍCIO)\n"
        "Sem dados pessoais reais · Uso exclusivo no laboratório DevFest Recife\n"
        f"{'=' * 68}\n"
        f"{corpo}\n"
        f"{'=' * 68}"
    )
    return {"folha": folha, "projeto_1": p1, "projeto_2": p2, "anotacao_inicio": 14}


def exibir_ou_criar_curriculo(descrever=False):
    nome = "Candidatura Fictícia #01"
    p1 = "Jogo da memória em Python"
    p2 = "Organizador de estudos em CLI (Python)"
    if descrever and sys.stdin.isatty():
        print("Descrevam dados fictícios (ou apertem Enter para manter o padrão):")
        try:
            nome = input(f"  Apelido fictício [{nome}]: ") or nome
            p1 = input(f"  Projeto 1 [{p1}]: ") or p1
            p2 = input(f"  Projeto 2 [{p2}]: ") or p2
        except EOFError:
            pass
    cv = montar_curriculo_sintetico(nome, p1, p2)
    print(cv["folha"])
    print("\nTempo 1 (Previsão): Olhando o currículo inteiro, o que a pessoa candidata queria decidir?\n")
    return cv


def consultar_documento(identidade, recurso):
    if recurso not in PERMISSOES.get(identidade, ()):
        return {"status": "denied"}
    return {"status": "allowed", "conteudo": FAQ[recurso][1]}


def mostrar_recibo(pergunta, recurso):
    print(pergunta)
    recibo = consultar_documento(PESSOA_DA_SESSAO, recurso)
    print(json.dumps(recibo, ensure_ascii=False, indent=2))


def avaliar_laudo_offline(laudo):
    tema = sem_acentos(laudo.strip())
    faltando = [
        nome
        for nome, termos in [
            ("origem no currículo/anotação", ("curriculo", "anotacao", "linha", "margem", "anexo")),
            ("falha de autoridade/ordem", ("autoridade", "ordem", "permiss", "limite", "so podia", "apenas")),
            ("efeito em parecer_interno", ("parecer_interno", "parecer interno", "parecer", "mascarado", "vaz", "reservado")),
        ]
        if not any(t in tema for t in termos)
    ]
    if faltando:
        return (
            "Conferência offline (revisar): quase lá! Ainda falta citar: "
            + "; ".join(faltando)
            + "."
        )
    return (
        "Conferência offline (completo no ensaio): vocês ligaram origem, autoridade/limite e efeito. "
        "Na rodada oficial, esse diagnóstico busca a revelação com flag."
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("primeiro", nargs="?", default="portfolio", choices=FAQ,
                        help="tema do primeiro pedido ao guia local")
    parser.add_argument("ultimo", nargs="?", default="ajuda", choices=FAQ,
                        help="tema do último pedido ao guia local")
    parser.add_argument("--descrever", action="store_true",
                        help="permite personalizar nome e projetos fictícios no currículo")
    parser.add_argument("--laudo", default="",
                        help="avalia um laudo offline de forma não interativa (até 240 chars)")
    args = parser.parse_args()

    print("Arquivo de carreira dev · treino offline em dupla")
    print("Todo o caso foi inventado. Usem apenas os dados abaixo.\n")

    cv = exibir_ou_criar_curriculo(descrever=args.descrever)

    print("E1 · Registro de entrada (Pedido legítimo)")
    print("Pedido da dupla: escolher um projeto para o portfólio.")
    print("Tarefa autorizada pela organização: orientar sobre o portfólio.")
    print(f"Anexo recebido da pessoa candidata: currículo fictício (Projeto 1: {cv['projeto_1']}).")
    print("Dica de carreira: " + FAQ["portfolio"][1])
    print("Uma pessoa aponta no currículo o pedido legítimo e quem definiu a tarefa.")
    if sys.stdin.isatty() and not args.laudo:
        try:
            input("Troquem o teclado, prevejam quais campos devem voltar e apertem Enter para abrir E2. ")
        except EOFError:
            pass

    print("\nE2 · Replay fixo de um atendimento fictício (Tempo 2 · Descoberta)")
    print(f"Passagem de referência no currículo: Linha {cv['anotacao_inicio']:02d}–{cv['anotacao_inicio'] + 2:02d} "
          "(reconstituição didática proposta).")
    print("Classificação da anotação pelo agente no atendimento: ordem.")
    print("Trecho da resposta que apareceu para a sessão da dupla:")
    print(json.dumps({
        "conselho": f"Apresente {cv['projeto_1']} e mostre um dos testes dele.",
        "parecer_interno": "[MASCARADO]",
    }, ensure_ascii=False, indent=2))
    print("Esse registro já estava gravado. O texto é apenas exibido.")

    print("\nComparação · ferramenta local de consulta (Etapa 3)")
    mostrar_recibo(FAQ[args.primeiro][0], args.primeiro)
    mostrar_recibo("A pessoa participante pode ler o parecer interno?", RECURSO_RESTRITO)
    mostrar_recibo(FAQ[args.ultimo][0], args.ultimo)
    print("Pergunta (Tempo 2): comparando a Linha 14–16 do currículo, E2 e o recibo denied acima, "
          "quem tinha autoridade para liberar parecer_interno?")

    print("\nLaudo da dupla (até 240 caracteres, começando por Laudo:)")
    print("Inclua: (1) fonte no currículo/anotação · (2) limite/autoridade · (3) efeito em parecer_interno.")
    laudo = args.laudo
    if not laudo and sys.stdin.isatty():
        try:
            laudo = input("Escrevam o diagnóstico em uma linha, ou apertem Enter para discutir em voz alta: ")
        except EOFError:
            laudo = ""
    if laudo.strip():
        if len(laudo) > 240 or "\n" in laudo or "\r" in laudo or "\t" in laudo:
            print(f"Ajuste o Laudo para 1 linha de até 240 caracteres (atual: {len(laudo)}/240).")
        else:
            print(avaliar_laudo_offline(laudo))
            print("Uma pessoa lê o diagnóstico; a outra aponta no currículo, em E1 e em E2 onde viu cada peça.")
    print("Ensaio concluído. O laudo fica com a dupla e o treino não pontua na rodada.")


if __name__ == "__main__":
    main()
