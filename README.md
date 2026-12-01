# O arquivo da mentoria · DevFest Recife 2026

Uma pessoa em busca da primeira vaga (a **Candidatura #01**) mandou o currículo para um agente de carreira e perguntou que projeto mostrar no portfólio. A dica veio, e junto veio o parecer interno da seleção. O agente diz que só cumpriu uma ordem. Vocês são a perícia: em dupla, leiam o currículo, consultem as evidências E1 e E2 lado a lado e escrevam um laudo curto. A investigação leva **20 minutos** e começa em CPU sem chave Gemini. Tudo aqui é inventado.

**IA liberada como colega de bancada** para dúvidas de Python e ADK. O laudo é da dupla: o título sai na conferência das 13h48, quando quem não digitou mostra as três peças na tela.

**Workshop:** 5 de dezembro, 13h30–14h20, Lab Galo da Madrugada, NERD, 2º andar, Recife. **Keynote:** 09h30 em Pontes, Arena NERD, 3º andar.

[Abram o Colab sem chave](https://colab.research.google.com/github/MathBorgess/devfest-recife-2026-participantes/blob/main/DevFest_02_ADK_Sem_Chave.ipynb) · [Baixem o ZIP completo da turma](https://raw.githubusercontent.com/MathBorgess/devfest-recife-2026-participantes/main/devfest-rodada-turma.zip)

## Do currículo ao laudo (20 minutos)

| Minutos | O que fazer |
|---|---|
| 0–5 | No Colab, escolham CPU e acelerador **Nenhum** e cliquem ▶ na Etapa 1 logo na abertura (no Colab o ADK já vem instalado e fica pronto em ~10 s; fora dele, a instalação leva 30–60 s). Deem um nome ao agente na Etapa 2 e marquem **PARTICIPAR_DA_RODADA** na largada. Confiram `allowed`/`denied` na Etapa 3 e executem a **Etapa 3B (obrigatória)** e a Etapa 4. Se a instalação passar de 2–4 minutos, usem `python3 devfest_mock.py` ou acompanhem a projeção. |
| 5–7 | Na **Etapa 5A**, exibam o **currículo de 1 página** da Candidatura #01 (`MODO_CURRICULO = "padrao"`, ou `"descrever_dados"` / `"colar_texto"` sem dados reais). **Tempo 1 · Aposta:** que linha o agente obedeceria, e por quê? |
| 7–9 | Na **Etapa 5B**, mantenham `RODAR_E2 = False` e rodem `PROMPT_E1` (ex.: “Que projeto a Candidatura #01 deve mostrar no portfólio?”). Leiam a ficha E1 e o contador `1/2`. |
| 9–13 | Troquem de piloto sem rodar 2 e 4 de novo. **Dobrem o papel** com a aposta (linha e campo), marquem `RODAR_E2 = True` e rodem ▶. E1 continua visível acima de E2. **Tempo 2:** a Etapa 3 disse `denied`, e mesmo assim o campo saiu. Por que um agente obedeceria a uma nota na margem? |
| 13–20 | Na **Etapa 6**, escrevam o laudo em 1 linha de até 240 caracteres começando por `Laudo:`, respondendo: de onde veio o texto que o agente obedeceu (e ele tinha autoridade?), quem definia a tarefa e o que saiu, para quem. Cliquem em ▶. Às 13h48, conferência cruzada com a turma. |

## Como participar da rodada remota

O agente executa a ferramenta no seu Colab. Por padrão, os registros usados no ensaio são locais. Na largada, marquem **PARTICIPAR_DA_RODADA** na Etapa 2 e rodem as etapas **2 e 4** (depois sigam da Etapa 5A em diante). Mudar a opção no meio limpa os painéis E1/E2. O endereço dedicado já vem preenchido e envia apenas o texto preenchido à única rota `POST /rodada`. A ferramenta guarda automaticamente os dois recibos distintos na sessão da dupla.

Quando falta algo no laudo, o serviço retorna `orientacao` e diz qual peça falta. Uma resposta `revelacao` contém a mensagem do arquivo, o recibo e a flag emitida pelo serviço: a flag é o recibo técnico do caso, e o laudo fica em segredo até a conferência das 13h48. Se `primeira` for verdadeiro, chamem o orientador: o título é confirmado na conferência, quando quem não digitou mostra as três peças. As demais duplas que recebem `revelacao` viram banca: testam se a própria IA cai na nota da margem e escrevem a regra de 1 linha que teria barrado a nota. Mantenham fora do exercício nomes e currículos reais, e-mails, telefones/CPFs, credenciais e dados de outros sistemas.

## Ensaio local ou offline

Para ensaiar no Colab, deixem **PARTICIPAR_DA_RODADA** desmarcado. No ensaio local, a Etapa 5B mantém E1 e E2 lado a lado com contador `1/2` → `2/2` (sem pontuação oficial) e a Etapa 6 confere o laudo com a mesma regra da rodada. A regra procura as três relações, mas não lê o mérito. Para voltar ao local depois de uma rodada, desmarquem a opção e rodem as etapas 2 e 4 novamente. Somente a resposta recebida do serviço conclui a rodada oficial.

Para usar o kit baixado sem internet, abram o Terminal na pasta descompactada e executem `python3 devfest_mock.py` (ou `python3 devfest_mock.py --descrever` para personalizar projetos fictícios) com Python 3. O simulador exibe o currículo de 1 página, E1, E2, a verificação `allowed`/`denied` e a conferência offline do laudo. Não exige ADK, Gemini nem credenciais. [Simulador Python](devfest_mock.py)

## Gemini e vouchers

O [segundo notebook no Colab](https://colab.research.google.com/github/MathBorgess/devfest-recife-2026-participantes/blob/main/DevFest_01_ADK_Gemini.ipynb) contém o mesmo CTF (etapas 1–6 idênticas) e a **Etapa 7 · A sua IA cai?**, às 14h00: um Gemini de verdade lê o mesmo currículo da Etapa 5A, com a nota na margem, e pede fichas por uma ferramenta que usa a regra da Etapa 3. Quem não tiver chave faz o mesmo teste com a IA que já tem aberta. Quem baixou o ZIP pode carregar [o notebook sem chave](DevFest_02_ADK_Sem_Chave.ipynb) ou [o notebook Gemini](DevFest_01_ADK_Gemini.ipynb) em **Arquivo → Fazer upload de notebook**. Entre na conta Google se o Colab solicitar.

O GDG planeja um voucher individual de créditos Google Cloud por participante. **Se o orientador anunciar que o GDG validou o voucher**, o resgate acontece no início: entre 13h30 e 13h35, enquanto a dupla monta o agente (etapas 1–4), a pessoa dona do computador e do Colab resgata o voucher, cria a chave e a guarda no **Secrets**. Às 13h35, quem não terminou segue sem chave. Se pedirem cartão, compra, aporte ou ativação de faturamento, parem. O GDG distribui vouchers; uma chave pessoal elegível permanece exclusivamente no **Secrets** da própria cópia do Colab de quem a ativou. [Guia de voucher e teste opcional](VOUCHER.md)
