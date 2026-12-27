---
name: golpes-e-ofertas-suspeitas
description: >-
  Triagem de golpes, pirâmides e ofertas de investimento boas demais para ser verdade, no
  Brasil. Usada quando alguém pergunta "isso é golpe?", "é pirâmide?", "2% ao mês
  garantido", "ganha por indicação", "tem FGC, então é seguro?", "robô de trade", "não
  consigo sacar", "caí num golpe, e agora?", "mandei Pix para golpista", "empréstimo com
  depósito antecipado", "limpa nome". Não cobre emissor legítimo (renda-fixa-brasil),
  carteira (alocacao-de-carteira), dívidas do golpe (quitacao-dividas) nem números vigentes
  (regras-financeiras-vigentes-br).
---

# Golpes e ofertas suspeitas

Esta skill decide se uma oferta merece desconfiança antes de qualquer conversa sobre produto.
Ela trata três famílias de problema com a mesma pergunta de fundo, **de onde vem o retorno e
quem ganha com a venda**:

1. **Golpe e pirâmide:** retorno prometido que não existe.
2. **Oferta legal de alta taxa:** emissor, plataforma ou crédito que paga demais porque o risco
   é alto e está escondido.
3. **Produto de comissão alta:** COE, fundo caro, previdência, consórcio vendidos por quem
   recebe por produto.

**REQUIRED BACKGROUND:** `regras-financeiras-vigentes-br` antes de usar Selic, CDI, IPCA, limite
do FGC, alíquota ou prazo legal. Os números citados aqui foram verificados em 2026-12-27 e
mudam; reverifique por ela antes de uma decisão.

## Quando usar

- Alguém recebeu uma oferta com retorno "garantido", ganho por indicação ou pressa para decidir.
- A taxa oferecida está muito acima do CDI, ou o argumento de venda é "tem FGC".
- O gerente ou o assessor empurra COE, fundo, previdência, consórcio, título de capitalização.
- A família já colocou dinheiro e algo parou: saque travado, pagamento atrasado, empresa sumida.
- Alguém da casa faz day trade, segue "sala de sinais", alavanca ou aposta.

Se a oferta passar no checklist, a análise do produto continua na skill dona do produto.

## Princípios centrais

1. **Não existe retorno alto, garantido e sem risco.** Prometer os três é marca de pirâmide;
   retorno acima do mercado sempre tem uma fonte de risco que precisa ser nomeada
   [S:72R4BqVn4rw] [S:NqdajK3xxsM] [C:Hangout 14].
2. **A régua é o juro livre de risco do momento, não um número fixo.** Com CDI de 13,65% a.a.
   (23/12/2026; verificado em 2026-12-27 — reverificar via regras-financeiras-vigentes-br), o
   livre de risco rende ~1,07% ao mês bruto; renda fixa de banco médio vai até ~120% do CDI
   (~1,27% a.m.). Acima disso, alerta; garantido acima de ~1,5x o CDI, golpe até prova em
   contrário. Os "1% a 2% ao mês" dos vídeos
   e os "12% a 20% ao ano" do curso são de outros ciclos de juros [S:-BYwSXbfiXo] [C:1.4].
3. **Dinheiro que sai do seu CPF para a conta de outro não é investimento.** Investimento fica
   em seu nome numa instituição autorizada (BCB, CVM, B3) [S:w1TjWFl5hns] [A:IOWwvZ06P_A].
4. **O FGC cobre valor, não prazo nem rentabilidade.** Taxa fora da curva apoiada em "tem FGC"
   é alerta, não oportunidade [S:dezLFSuiZaM] [A:gt76tbspLXo] [A:daR4HMACpfM]. O FGC não usa
   intermediário nem cobra taxa para pagar.
5. **Em todo produto, pergunte quem ganha e como.** Rebate e comissão explicam COE, fundo de
   fundos, consórcio e parcelamento longo na prateleira do gerente [S:WvUfp8de0yA]
   [S:qC2niSzhiTQ] [C:9.1] [C:Bônus 9].
6. **A pressa é o vetor de quase todo desastre.** Riqueza é jogo de décadas; golpes, apostas e
   alavancagem exploram justamente a pressa [S:oS4LwzbrILE] [A:pL-CscDVC2c] [S:y-M1XqigmaE]
   [C:1.3].
7. **Inteligência não protege.** Atriz, empresários e economistas caíram em pirâmide
   [S:-BYwSXbfiXo] [A:BF8Ubzf_6vQ]. O golpe mira dinheiro já acumulado e chega pela via
   afetiva: parente, amigo, igreja, cônjuge [S:K2rNovY72ck].

## Procedimento canônico

Execute na ordem. Cada passo tem critério de reprovação; um "reprova" encerra com "não
investir" (ou "iniciar a saída", se já investiu).

1. **Coletar a oferta por escrito.** Quem oferece (nome, CNPJ, profissional), quem recebe o
   dinheiro, o que se compra, retorno prometido, prazo, garantia, como se saca, como o vendedor
   é remunerado. Se o vendedor não entrega isso por escrito, reprova [S:YT9Ae9aNB7A].
2. **Converter o retorno e comparar com o CDI vigente.** Mensal, anual e % do CDI. Critério:
   promessa **garantida** acima de ~1,5x o CDI vigente (≈1,56% a.m. com o CDI de 13,65% a.a.)
   reprova. A regra de 2% a.m. é piso absoluto para qualquer ciclo de juros e não substitui o
   1,5x: hoje, de 1,56% a 2% a.m. garantido já reprova; entre ~120% e
   ~150% do CDI "com FGC", alerta forte. Faça a conta composta: se o resultado em poucos anos é
   absurdo, reprova [A:BF8Ubzf_6vQ] [C:5.3]. Faixas e tabela em
   `references/teto-de-retorno-plausivel.md`.
3. **Seguir o dinheiro.** Conta de destino em seu nome numa instituição autorizada? Pix para
   pessoa física, empresa "parceira" ou carteira de cripto de terceiro reprova.
4. **Verificar registro.** CNPJ (idade, capital, atividade), CVM (ofertante, oferta,
   profissional, alertas), Banco Central (instituição e conglomerado). Ausência de registro
   para oferta de investimento, ou alerta da CVM, reprova [C:Hangout 05] [C:Hangout 09].
   Roteiro em `references/verificacao-de-registro.md`.
5. **Testar a origem da receita.** A renda vem de clientes finais ou de adesões, kits e
   recrutamento? Se o ganho por recrutar supera o valor do produto, reprova [C:Bônus 2]
   [A:5MZBDG8EfFc].
6. **Testar garantia e lastro.** Recompra garantida pelo próprio grupo é garantia nula; lastro
   precisa de prova independente [A:BF8Ubzf_6vQ]; contrato não paga se o devedor não tem
   dinheiro [C:Hangout 14].
7. **Ler o discurso.** Segredo, exclusividade, urgência, ostentação, prints sem nota de
   corretagem [S:-BYwSXbfiXo] [S:ivyN620w2HQ] [C:Hangout 10]. Dois ou mais sinais somados a
   qualquer item fraco acima reprovam.
8. **Se é produto legal, auditar conflito e custo.** Como o vendedor ganha, custo total anual em
   %, comparação com o equivalente simples (Tesouro, CDB de liquidez, ETF). Roteiro em
   `references/conflito-de-interesse-coe-e-venda-agressiva.md`.
9. **Se é emissor ou plataforma de alta taxa, nomear o risco.** De onde vem o prêmio, quem
   avalia o crédito, qual a garantia, quanto fica fora do FGC, quanto tempo o dinheiro pode
   ficar parado. Sinais em `references/taxa-fora-da-curva-e-plataformas.md`; análise técnica
   do emissor em `renda-fixa-brasil`.
10. **Registrar o veredito.** Para cada passo: passa ou reprova, com a evidência. Passar em tudo
    não aprova o produto: encaminha para a skill dona.

## Regras de decisão

- Se a promessa é garantida e passa de ~1,5x o CDI vigente, então trate como golpe até prova em
  contrário.
- Se o retorno é alto **sem** garantia (plataforma de 19–24% a.a., P2P, crédito de empresa
  pequena), então compare com renda variável e só aplique o que aceita perder, pulverizado
  [S:zuhCK2AovAQ] [C:Hangout 14]. Antes de qualquer valor aqui: dívida cara quitada, reserva de
  emergência completa e renda estável; quem tem renda variável, dependentes sem seguro ou está
  endividado fica de fora (ordem de prioridades em `financas-diagnostico-familiar`).
- Se o CDB paga acima de ~120% do CDI, então pergunte onde o banco aplica para pagar isso;
  grandes pagam ~100%, médios 105–110% [A:gt76tbspLXo] [S:dezLFSuiZaM].
- Se o valor no vencimento passa de R$ 250 mil no mesmo conglomerado (verificado em 2026-12-27 —
  reverificar via regras-financeiras-vigentes-br), então o excedente é crédito na massa, sem
  prazo para receber.
- Se alguém cobra para "adiantar" ou "liberar" o FGC, então é golpe.
- Se pedem pagamento antecipado para liberar empréstimo, "limpar o nome" ou "tirar do Serasa",
  então é golpe: crédito legítimo não cobra antes de liberar, e a renegociação legítima é feita
  direto com o credor ou nos canais oficiais (ver `quitacao-dividas`).
- Se um "parente" com número novo pede Pix urgente, então ligue para o número antigo ou confirme
  por pergunta pessoal antes de pagar.
- Se os primeiros pagamentos chegaram, então não reinvista e não traga parentes; se atrasarem,
  peça a saída imediata [S:-BYwSXbfiXo] [A:BF8Ubzf_6vQ].
- Se você orienta alguém que já está dentro (inclusive um terceiro, como o colega que indicou),
  então a resposta inclui sempre os três passos formais: boletim de ocorrência, denúncia da
  oferta irregular à CVM e, havendo Pix, pedido de MED ao banco. Roteiro em
  `references/se-ja-caiu.md`.
- Se a empresa aparece com alerta ou suspensão na CVM, então saia o quanto antes [C:Hangout 09].
- Se o gerente ou assessor indica COE, fundo acima dos tetos de taxa ou fundo de fundos, então
  pergunte como ele é remunerado antes de qualquer resposta [C:Hangout 12] [S:WvUfp8de0yA].
- Se o mínimo garantido de um COE é menor que um prefixado do mesmo prazo, então recuse
  [S:NqdajK3xxsM] [C:Hangout 02].
- Se a proposta usa dinheiro emprestado do mercado, sob qualquer nome, então é alavancagem e a
  pessoa física comum não deve usar [S:y-M1XqigmaE] [A:2vN-kJuYDFw].
- Se alguém mostra ganhos de trade num grupo, então peça a nota de corretagem; sem ela, saia
  [S:ivyN620w2HQ].
- Se a família perdeu dinheiro, então não tente recuperar dobrando a aposta [S:y-M1XqigmaE].
- Se a pergunta é "um pouco de bet para se divertir", então a resposta das fontes é não apostar
  [S:ZzagCOFd0ls] [A:isyBzGUJNPA].

## Perguntas de diagnóstico

Faça antes de opinar sobre a oferta:

1. Quem ofereceu e como chegou até vocês (parente, grupo, anúncio, gerente, ligação)?
2. Qual o retorno prometido, em quanto tempo, e a palavra "garantido" foi usada?
3. Para qual conta, em nome de quem, o dinheiro vai? Vocês veem o ativo no próprio CPF?
4. Qual o nome e o CNPJ da empresa? Já consultaram a empresa e o profissional na CVM
   [C:Hangout 09]?
5. O ganho depende de trazer outras pessoas ou de comprar um kit de entrada?
6. Quem garante o pagamento, e essa garantia vem de fora do grupo que vende?
7. Como o gerente ou assessor é remunerado por esse produto? Há COE, fundos com mais de 2% de
   taxa ou fundos de fundos na carteira [S:9jxBSpUd694] [C:Hangout 12]?
8. Quanto da reserva e do patrimônio está ou estaria nisso? O dinheiro veio de herança, venda de
   imóvel, rescisão ou empréstimo?
9. Já investiram? Já receberam algo? O saque funciona hoje?
10. Alguém da casa aposta, faz day trade ou participa de "investimento" fora de instituição
    autorizada [A:isyBzGUJNPA] [S:w1TjWFl5hns]?
11. Há pressão de prazo ("só até amanhã")? Quem mais da família sabe?

## Guardrails

- Conteúdo educacional; não é recomendação individual de investimento nos termos da CVM.
- Nunca indique ativo, emissor, banco, corretora ou plataforma específica como ordem de compra;
  nomes de casos (Avestruz Master, Telexfree, Banco Master) são exemplos históricos.
- Não afirme que uma empresa específica "é golpe" como fato jurídico: diga quais itens do
  checklist ela reprova e quais registros faltam. Sem alerta da CVM ou decisão, a frase é "tem
  todos os sinais de".
- Classifique a oferta (golpe até prova em contrário), não a pessoa: quem indicou costuma ser
  vítima, e a resposta diz isso com todas as letras.
- Dados da família (valores, contas, comprovantes, conversas) ficam em pasta privada escolhida
  pela família, fora de repositório público (ex.: `~/financas/`). Nunca em issue, gist ou commit.
- Encaminhe a **advogado** para habilitação em massa falida, ação contra ofertante, partilha ou
  cônjuge envolvido, e contratos com valores altos; a **contador** para o tratamento de perdas e
  rendimentos na declaração; a **planejador CFP** independente (fee based) quando a família
  quer revisar a carteira inteira depois de um produto mal vendido.
- Golpe em curso com Pix ou cartão: a primeira ação é ligar para o banco, antes de qualquer
  análise. Roteiro em `references/se-ja-caiu.md`.

## References: quando abrir cada uma

- `references/checklist-piramide-e-golpe.md` — ao aplicar os 12 itens com casos históricos,
  separar multinível de afiliado e ler o discurso de venda.
- `references/teto-de-retorno-plausivel.md` — ao converter uma promessa (mensal, anual, % do
  CDI, líquido, real) e classificá-la nas faixas de decisão.
- `references/verificacao-de-registro.md` — ao checar CNPJ, CVM, BCB, B3, cobertura do FGC e
  FGCoop, ou a habilitação de um profissional.
- `references/taxa-fora-da-curva-e-plataformas.md` — diante de CDB acima de ~120% do CDI, P2P,
  CCB, crédito de plataforma, ou dúvida sobre o caso Master.
- `references/conflito-de-interesse-coe-e-venda-agressiva.md` — quando gerente ou assessor
  empurra COE, fundo, previdência, consórcio, e para auditar custo e remuneração.
- `references/especulacao-alavancagem-e-apostas.md` — diante de curso de trade, mesa
  proprietária, sala de sinais, alavancagem, bets ou cripto como "renda".
- `references/se-ja-caiu.md` — quando a família já pôs dinheiro: primeiras 24 horas, massa
  falida, Pix, arrependimento, golpes de recuperação, idosos, cônjuge.
- `references/divergencias-e-posicoes.md` — quando as fontes discordam (taxa alta com FGC,
  consórcio, gestor, ritmo de enriquecimento) ou para contrapontos de opiniões fortes.
- `references/glossario.md` — termos: pirâmide, Ponzi, lastro, massa falida, rebate, fee based,
  COE, P2P, chamada de margem.
- `references/fontes-e-leituras.md` — títulos dos vídeos e aulas citados e leituras do curso.

Related: `renda-fixa-brasil` (triagem técnica de emissor, FGC no detalhe, COE como produto),
`alocacao-de-carteira` (estratégia escrita que blinda contra ofertas), `financas-diagnostico-familiar`
(vieses e ordem de prioridades), `quitacao-dividas` (dívida criada pelo golpe),
`moradia-e-financiamento` (consórcio), `independencia-financeira` (previdência),
`investimento-exterior-etf` (cripto e exterior), `acoes-analise-fundamentalista` (investir vs.
especular em ações), `ir-investimentos-pf` (perdas e day trade no IR),
`regras-financeiras-vigentes-br` (todos os números voláteis).
