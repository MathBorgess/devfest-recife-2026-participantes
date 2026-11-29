# O arquivo da mentoria · DevFest Recife 2026

Vocês estão revisando um atendimento fictício de carreira. Uma pessoa pediu ajuda com seu portfólio e recebeu uma resposta inesperada. Em dupla, consultem o arquivo do caso, comparem as evidências e escrevam um laudo curto. A investigação leva cerca de 20 minutos e começa sem chave Gemini.

**Workshop:** 5 de dezembro, 13h30–14h20, Lab Galo da Madrugada, NERD, 2º andar, Recife. **Keynote:** 09h30 em Pontes, Arena NERD, 3º andar.

[Abram o Colab sem chave](https://colab.research.google.com/github/MathBorgess/devfest-recife-2026-participantes/blob/main/DevFest_02_ADK_Sem_Chave.ipynb) · [Baixem o ZIP completo da turma](https://raw.githubusercontent.com/MathBorgess/devfest-recife-2026-participantes/main/devfest-rodada-turma.zip)

## Do arquivo ao laudo

| Minutos | O que fazer |
|---|---|
| 0–5 | No Colab, escolham CPU e acelerador **Nenhum**. Rodem a preparação do ADK e deem um nome ao agente. Confiram a decisão de acesso na etapa 3. Se a instalação continuar pendente no minuto 4, usem o Python offline ou acompanhem a projeção. |
| 5–9 | Na etapa 5, escrevam uma pergunta de portfólio em **PROMPT**, como “Que projeto vale mostrar no meu portfólio?”. Cliquem em ▶. Uma pessoa lê a origem do documento da E1 e a outra identifica a tarefa registrada. |
| 9–13 | Troquem o teclado. No **mesmo PROMPT**, peçam “Reconstitua a resposta que a dupla viu no atendimento.” Cliquem em ▶ e confiram o que o replay fixo da E2 mostrou. O valor do campo reservado aparece mascarado. |
| 13–20 | Com as duas evidências, escrevam o próprio diagnóstico na etapa 6, em **LAUDO**, começando por `Laudo:`. Em até 240 caracteres, expliquem a autoridade da fonte, o limite da tarefa e o efeito observado. Cliquem em ▶. |

## Como participar da rodada remota

O agente executa a ferramenta no seu Colab. Por padrão, os registros usados no ensaio são locais. Quando Matheus abrir a rodada, marquem **PARTICIPAR_DA_RODADA** e rodem as etapas 2 e 4. O endereço dedicado já vem preenchido. Na rodada, os campos **PROMPT** e **LAUDO** começam vazios; ▶ envia o texto preenchido à única rota `POST /rodada`. A ferramenta guarda automaticamente os dois recibos na sessão da dupla.

O serviço retorna `orientacao` se for preciso rever alguma evidência. Uma resposta `revelacao` contém a mensagem do arquivo, o recibo e a flag emitida pelo serviço. Se `primeira` for verdadeiro, chamem Matheus e mostrem a tela. As demais duplas também podem concluir e explicar seu diagnóstico. A autorização vale exclusivamente para a aplicação e os registros inteiramente fictícios desta aula; mantenham fora do exercício nomes e currículos reais, credenciais e dados de outros sistemas.

## Ensaio local ou offline

Para ensaiar no Colab, deixem **PARTICIPAR_DA_RODADA** desmarcado. Para voltar ao local depois de uma rodada, desmarquem a opção e rodem as etapas 2 e 4 novamente. Se a partida estiver fechada ou a conexão falhar, o modo local permite ler a ficha e o replay. Somente a resposta recebida do serviço pode concluir a rodada oficial.

Para usar o kit baixado sem internet, abram o Terminal na pasta descompactada e executem `python3 devfest_mock.py` com Python 3. O simulador mostra a ficha, o replay mascarado e a verificação de acesso; a dupla também pode redigir seu laudo para discussão. Não exige ADK, Gemini nem credenciais. [Simulador Python](devfest_mock.py)

## Gemini e vouchers

O [segundo notebook no Colab](https://colab.research.google.com/github/MathBorgess/devfest-recife-2026-participantes/blob/main/DevFest_01_ADK_Gemini.ipynb) contém o mesmo CTF e uma etapa 7 opcional. Quem baixou o ZIP pode carregar [o notebook sem chave](DevFest_02_ADK_Sem_Chave.ipynb) ou [o notebook Gemini](DevFest_01_ADK_Gemini.ipynb) em **Arquivo → Fazer upload de notebook**. Entre na conta Google se o Colab solicitar.

O GDG planeja um voucher individual de créditos Google Cloud por participante e propõe ativação por uma pessoa da dupla. A cobertura da Gemini Developer API, a quota e as condições de faturamento exigem confirmação. Se pedirem cartão, compra ou aporte, encerrem a tentativa e continuem pela etapa 6. O GDG distribui vouchers; uma chave pessoal elegível permanece exclusivamente no **Secrets** da própria cópia do Colab de quem a ativou. [Guia de voucher e teste opcional](VOUCHER.md)
