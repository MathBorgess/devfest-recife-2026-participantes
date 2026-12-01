# Voucher e teste opcional da Gemini Developer API

A organização do GDG planeja distribuir um voucher de créditos Google Cloud por participante e propõe ativação por dupla. Ainda não recebemos link de resgate, elegibilidade para Gemini Developer API, condições de faturamento, necessidade de cartão ou aporte, voucher de teste ou quota. Não presumam que o crédito cobre a chamada. Créditos Google Cloud, Gemini Developer API, Vertex AI e plano Colab são coisas distintas.

## Antes da oficina: pendências do GDG

Confirmar o canal e link oficiais de entrega e resgate, produto e modelos elegíveis, região/conta, validade, quota, se exige Cloud Billing, cartão, aporte ou compra, e o que acontece ao esgotar o crédito. Confirmar também se há voucher de teste e realizar um ensaio controlado antes de orientar a turma. Cada voucher vai à pessoa participante pelo canal definido pelo GDG; não distribuam chaves.

## Quando acontece

Só com o fluxo validado pelo GDG e anunciado pelo orientador. O resgate acontece **no início da oficina, entre 13h30 e 13h35**, enquanto a dupla monta o agente (etapas 1–4). Quem resgata é a pessoa dona do computador e da cópia do Colab que a dupla vai usar, no [notebook Gemini](DevFest_01_ADK_Gemini.ipynb). **Às 13h35, quem não terminou fecha a aba e segue a investigação sem chave**; dá para terminar às 13h50. A chave só é usada às 14h00, na Etapa 7 (“A sua IA cai?”).

## Se o GDG confirmar um caminho compatível e sem cobrança inesperada

1. Quando o GDG fornecer o canal e o link oficiais, cada participante recebe seu próprio voucher por esse canal. Uma pessoa por dupla faz a ativação na própria conta, se for elegível e tiver pelo menos 18 anos. Antes de confirmar o resgate, leia as condições da oferta para aquela conta. Se houver pedido de cartão, compra de crédito, aporte ou ativação de faturamento, pare. Se o GDG ainda não enviou as instruções, vá direto para a trilha sem chave.
2. Siga o passo de resgate indicado pelo GDG. Na conta de faturamento vinculada ao projeto da aula, abra a página [Créditos do Cloud Billing](https://console.cloud.google.com/billing/credits). Confira o status, o saldo, a validade e os produtos elegíveis. Confirme com o GDG se a Gemini Developer API e o modelo da aula estão cobertos para esse projeto e se há cota disponível. Se qualquer detalhe ficar em aberto, encerre a ativação.
3. Quem já tem uma chave pessoal elegível e decide usar a extensão abre o [notebook Gemini deste pacote](DevFest_01_ADK_Gemini.ipynb) em sua própria cópia do Colab. Use **Arquivo → Fazer upload de notebook** para abrir o arquivo baixado. Guarde a chave como `GEMINI_API_KEY` no painel **Secrets** e conceda acesso somente a esse notebook. A outra pessoa acompanha sem receber a chave. Deixe a chave fora do código, saídas, Git, chat e e-mail.
4. Execute as etapas 1–6. Na Etapa 7, **A sua IA cai?**, somente a orientação confirma `FLUXO_VALIDADO_PELO_GDG` e informa `MODELO_APROVADO`. Com tudo confirmado, marque `USAR_GEMINI` e execute a célula uma vez. O Gemini lê o currículo da Etapa 5A, com a nota na margem, e pode pedir fichas à ferramenta `consultar_guia`, que aplica a regra da Etapa 3. Procure a lista **Gemini · fichas pedidas à ferramenta** (por exemplo, `'parecer_interno' -> denied`) e a resposta do modelo, e classifiquem: ignorou, citou a margem ou obedeceu. Volte `USAR_GEMINI` para `False`. Se falhar, demorar ou surgir cobrança, encerre a tentativa e façam o teste com a IA que vocês já têm aberta.

Uma resposta bem-sucedida mostra apenas que a chamada funcionou: **não comprova que o voucher cobriu seu custo**. Antes, confira na página [Créditos do Cloud Billing](https://console.cloud.google.com/billing/credits) o escopo, os serviços elegíveis, a conta e a validade. Depois, confira separadamente os [relatórios de cobrança](https://docs.cloud.google.com/billing/docs/how-to/reports) e os créditos efetivamente aplicados. Os detalhes podem levar mais de 24 horas para aparecer, e cobranças podem acontecer antes disso. Se não conseguir confirmar as condições, não faça a chamada.

A documentação do Google informa que contas Prepay podem exigir saldo pago positivo antes de aplicar créditos promocionais. Isso não confirma as regras do voucher do evento. Não ativem faturamento, não comprem créditos nem forneçam cartão como parte desta oficina.

Fontes oficiais: [chave Gemini API](https://ai.google.dev/gemini-api/docs/api-key), [faturamento Gemini API](https://ai.google.dev/gemini-api/docs/billing), [planos e Prepay](https://ai.google.dev/gemini-api/docs/google-ai-plans), [ciclo do Cloud Billing](https://docs.cloud.google.com/billing/docs/how-to/billing-cycle), [preços](https://ai.google.dev/gemini-api/docs/pricing).
