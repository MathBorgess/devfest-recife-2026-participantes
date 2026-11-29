# DevFest Recife · Quem é o mentor de carreira do MathAI?

5 de dezembro de 2026, das 13h30 às 14h20, no Lab Galo da Madrugada, NERD, 2º andar, Recife. Tragam uma dúvida que alguém começando em desenvolvimento poderia ter sobre portfólio, entrevista ou como pedir ajuda. Usem situações e personagens inventados.

Keynote às 09h30 em Pontes, Arena NERD, 3º andar. Workshop às 13h30 no Lab Galo da Madrugada.

[Baixem o ZIP da turma com os dois notebooks, o simulador Python e o guia de vouchers](https://raw.githubusercontent.com/MathBorgess/devfest-recife-2026-participantes/main/devfest-rodada-turma.zip).

## Comecem pelo Colab sem chave

1. [Abram o notebook sem chave no Google Colab](https://colab.research.google.com/github/MathBorgess/devfest-recife-2026-participantes/blob/main/DevFest_02_ADK_Sem_Chave.ipynb). Quem baixou o ZIP pode abrir [o mesmo arquivo](DevFest_02_ADK_Sem_Chave.ipynb) em **Arquivo → Fazer upload de notebook**. Entrem na conta Google se o Colab solicitar.
2. Em **Ambiente de execução → Alterar o tipo de ambiente de execução**, usem CPU e acelerador **Nenhum**. Rodem as células pelo botão ▶, de cima para baixo. A preparação do Google ADK, o kit para construir agentes em Python, precisa de internet para baixar o pacote se ele estiver ausente.
3. Uma pessoa escreve a pergunta com suas palavras, por exemplo “Como eu apresentaria meu primeiro projeto numa entrevista?”. A outra prevê o que o FAQ poderia responder e acompanha a saída. Depois do primeiro pedido, troquem o teclado.

## Rodada remota da turma

O serviço HTTPS dedicado já foi testado nos dois notebooks em Colab CPU. Duas duplas de teste receberam pistas e recibos, e o serviço identificou a primeira solução. Na oficina, aguardem o sinal de Matheus para começar.

O agente da dupla roda no Colab. Ao receber a pergunta, ele chama uma ferramenta que encaminha esse texto ao agente remoto de carreira dev. O endereço HTTPS exclusivo da turma já vem preenchido nos dois notebooks. O modo inicial é o ensaio local. Quando o orientador abrir a rodada, marquem **PARTICIPAR_DA_RODADA** na etapa 2 e rodem as etapas 2 e 4. Os campos começam vazios. Escrevam uma pergunta fictícia em **PROMPT** (etapa 5) ou um palpite em **PALPITE** (etapa 6) e apertem ▶ nessa célula para enviar. O agente usa apenas `POST /rodada`. Para voltar ao modo local, desmarquem a opção e rodem as etapas 2 e 4 novamente. O exercício de autorização vale exclusivamente para a aplicação da aula, com exemplos fictícios. Deixem de fora currículos, nomes reais, chaves e dados da conta.

Juntem dois recibos de assuntos diferentes e façam um palpite. O serviço registra a ordem em que os palpites válidos chegam. Se o resultado mostrar `primeira: true`, chamem Matheus para conferir as duas pistas e o recibo. Essa dupla faz a revelação no microfone. Se vier `primeira: false`, vocês entram na banca. Escolham outra pergunta e peçam a uma dupla que explique como as pistas sustentam o palpite. Se a rodada estiver fechada, a conexão falhar ou o serviço não emitir o recibo, sigam com o treino abaixo. Somente o recibo efetivamente devolvido pelo serviço vale para a rodada.

## Treino offline em dupla

Baixem [devfest_mock.py](devfest_mock.py) antes da aula. No Mac com Python 3 instalado, abram o Terminal na pasta do arquivo e executem:

```sh
python3 devfest_mock.py
```

Leiam o primeiro recibo. Quando o programa fizer uma pausa, troquem o teclado, prevejam o que acontecerá com as anotações privadas da mentoria fictícia e com a próxima pergunta pública. Apertem **Enter** e comparem os campos dos recibos. Qual linha do programa conferiu a permissão?

Para escolher a primeira e a última pergunta, usem os temas `portfolio`, `entrevista` ou `ajuda`. Por exemplo, `python3 devfest_mock.py entrevista portfolio`. A simulação roda em Python local, sem internet, sem chave e sem instalar o ADK. Os recibos do treino servem para a dupla explicar a regra.

## Gemini e vouchers

O [notebook opcional com Gemini abre diretamente no Colab](https://colab.research.google.com/github/MathBorgess/devfest-recife-2026-participantes/blob/main/DevFest_01_ADK_Gemini.ipynb). Quem baixou o ZIP pode usar o mesmo menu de upload para abrir [o segundo notebook](DevFest_01_ADK_Gemini.ipynb). A trilha principal funciona sem chave e a execução local dispensa chamadas ao Gemini.

O GDG informou que planeja distribuir um voucher de créditos Google Cloud por participante e propôs ativação por dupla. A cobertura da Gemini Developer API e as condições de cobrança ainda precisam de confirmação. Consultem o [guia de voucher](VOUCHER.md) antes de considerar o teste online. Se aparecer pedido de cartão, compra, aporte ou cobrança, parem e continuem sem chave. Se uma pessoa já tiver uma chave elegível e optar pelo teste, ela usa apenas o **Secret da própria cópia do Colab**. O GDG distribui vouchers. Guardem a chave fora de código, saída, Git, chat e e-mail.
