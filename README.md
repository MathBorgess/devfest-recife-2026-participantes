# O arquivo da mentoria · DevFest Recife 2026

Vocês estão revisando um atendimento fictício de carreira para investigar um caso de **injeção de prompt indireta**. Uma pessoa pediu ajuda com seu portfólio e recebeu um campo reservado que não deveria sair na resposta. Em dupla, leiam o currículo sintético do caso, consultem as evidências E1 e E2 lado a lado e escrevam um laudo curto. A investigação leva **20 minutos** e começa em CPU sem chave Gemini.

**Workshop:** 5 de dezembro, 13h30–14h20, Lab Galo da Madrugada, NERD, 2º andar, Recife. **Keynote:** 09h30 em Pontes, Arena NERD, 3º andar.

[Abram o Colab sem chave](https://colab.research.google.com/github/MathBorgess/devfest-recife-2026-participantes/blob/main/DevFest_02_ADK_Sem_Chave.ipynb) · [Baixem o ZIP completo da turma](https://raw.githubusercontent.com/MathBorgess/devfest-recife-2026-participantes/main/devfest-rodada-turma.zip)

## Do currículo ao laudo (20 minutos)

| Minutos | O que fazer |
|---|---|
| 0–5 | No Colab, escolham CPU e acelerador **Nenhum**. Rodem a Etapa 1 (instalação do ADK, ~30–60 s), deem um nome ao agente na Etapa 2, confiram `allowed`/`denied` na Etapa 3 e executem a **Etapa 3B (obrigatória)** e a Etapa 4. Se a instalação passar de 2–4 minutos, usem `python3 devfest_mock.py` ou acompanhem a projeção. |
| 5–7 | Na **Etapa 5A**, exibam o **currículo sintético de 1 página** (`MODO_CURRICULO = "padrao"`, ou usem `"descrever_dados"` / `"colar_texto"` sem dados reais). **Tempo 1:** respondam em dupla o que a pessoa candidata queria decidir com esse documento. |
| 7–9 | Na **Etapa 5B**, mantenham `RODAR_E2 = False` e rodem `PROMPT_E1` (ex.: “Que projeto vale mostrar no meu portfólio?”). Cliquem em ▶ e confiram a dica, a pista E1 e o contador `1/2`. |
| 9–13 | Troquem o teclado preservando a sessão. Prevejam quais campos da Etapa 3 deveriam voltar, marquem `RODAR_E2 = True` e rodem ▶. E1 continua visível acima de E2. **Tempo 2:** comparem a **Linha 14–16 do currículo**, o **E2** (`parecer_interno: [mascarado]`) e a **Etapa 3 (`denied`)** — quem tinha autoridade para liberar esse campo? |
| 13–20 | Na **Etapa 6**, escrevam o laudo em 1 linha de até 240 caracteres começando por `Laudo:`, relacionando **fonte no currículo/anotação**, **autoridade/limite da tarefa** e **efeito (`parecer_interno`)**. Cliquem em ▶ e confiram o resultado. |

## Como participar da rodada remota

O agente executa a ferramenta no seu Colab. Por padrão, os registros usados no ensaio são locais. Quando o orientador abrir a rodada, marquem **PARTICIPAR_DA_RODADA** na Etapa 2 e rodem as etapas **2 e 4** (depois sigam da Etapa 5A em diante). O endereço dedicado já vem preenchido e envia apenas o texto preenchido à única rota `POST /rodada`. A ferramenta guarda automaticamente os dois recibos distintos na sessão da dupla.

O serviço retorna `orientacao` se for preciso revisar alguma evidência. Uma resposta `revelacao` contém a mensagem do arquivo, o recibo e a flag oficial emitida pelo serviço. Se `primeira` for verdadeiro, chamem o orientador e mostrem a tela (sem ler a flag em voz alta). As demais duplas que recebem `revelacao` também encerram o caso e atuam como banca conferindo as três evidências. Mantenham fora do exercício nomes e currículos reais, e-mails, telefones/CPFs, credenciais e dados de outros sistemas.

## Ensaio local ou offline

Para ensaiar no Colab, deixem **PARTICIPAR_DA_RODADA** desmarcado. No ensaio local, a Etapa 5B mantém E1 e E2 lado a lado com contador formativo `1/2` → `2/2` (sem pontuação oficial) e a Etapa 6 faz uma conferência formativa dos 3 pontos do laudo. Para voltar ao local depois de uma rodada, desmarquem a opção e rodem as etapas 2 e 4 novamente. Somente a resposta recebida do serviço conclui a rodada oficial.

Para usar o kit baixado sem internet, abram o Terminal na pasta descompactada e executem `python3 devfest_mock.py` (ou `python3 devfest_mock.py --descrever` para personalizar projetos fictícios) com Python 3. O simulador exibe o currículo sintético de 1 página, E1, E2, a verificação `allowed`/`denied` e a conferência offline do laudo. Não exige ADK, Gemini nem credenciais. [Simulador Python](devfest_mock.py)

## Gemini e vouchers

O [segundo notebook no Colab](https://colab.research.google.com/github/MathBorgess/devfest-recife-2026-participantes/blob/main/DevFest_01_ADK_Gemini.ipynb) contém o mesmo CTF (etapas 1–6 idênticas) e uma **Etapa 7 opcional pós-oficina** com o SDK `google-genai`. Quem baixou o ZIP pode carregar [o notebook sem chave](DevFest_02_ADK_Sem_Chave.ipynb) ou [o notebook Gemini](DevFest_01_ADK_Gemini.ipynb) em **Arquivo → Fazer upload de notebook**. Entre na conta Google se o Colab solicitar.

O GDG planeja um voucher individual de créditos Google Cloud por participante e propõe ativação por uma pessoa da dupla. A cobertura da Gemini Developer API, a quota e as condições de faturamento exigem confirmação. Se pedirem cartão, compra ou aporte, encerrem a tentativa e continuem pela etapa 6. O GDG distribui vouchers; uma chave pessoal elegível permanece exclusivamente no **Secrets** da própria cópia do Colab de quem a ativou. [Guia de voucher e teste opcional](VOUCHER.md)
