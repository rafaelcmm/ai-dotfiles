# Entrevista financeira da família e guarda de dados privados

Como conduzir a conversa de diagnóstico, que perguntas fazer em que ordem, quando
interromper para tratar uma urgência e como guardar os dados da família sem expô-los.

## Conteúdo

- [Postura da conversa](#postura-da-conversa)
- [Privacidade: o que pedir e onde guardar](#privacidade-o-que-pedir-e-onde-guardar)
- [Ordem dos blocos](#ordem-dos-blocos)
- [Roteiro de perguntas por bloco](#roteiro-de-perguntas-por-bloco)
- [Sinais de urgência que interrompem a entrevista](#sinais-de-urgência-que-interrompem-a-entrevista)
- [Ficha-resumo da família](#ficha-resumo-da-família)
- [Devolutiva](#devolutiva)
- [Quando encaminhar a um profissional](#quando-encaminhar-a-um-profissional)

## Postura da conversa

- **Faça poucas perguntas por vez.** Três a cinco por mensagem, do bloco atual. Uma lista
  de 40 perguntas de uma vez é abandonada.
- **Aceite ordem de grandeza.** "Uns R$ 8 mil" basta para triagem. O número exato vem do
  diagnóstico de 3 meses (ver `diagnostico-do-curso.md`). A estimativa de cabeça costuma
  ficar longe da realidade, e isso é esperado, não falha da pessoa [C:2.3].
- **Pergunte o porquê, não só o quanto.** "Por que o dinheiro é importante para vocês?"
  ancora as metas e expõe incoerências entre o que se diz valorizar e onde o dinheiro vai
  [C:2.4][C:9.1].
- **Sem julgamento moral.** Responsabilização total ignora restrições reais e gera culpa
  paralisante; as próprias fontes reconhecem sorte, acesso e origem [S:TDxHCggWZJI]
  [S:PuGh2XT-RmM]. Descreva o padrão observado ("o custo fixo leva 55% da renda"), não o
  caráter ("vocês gastam mal").
- **Os dois do casal, quando houver.** O plano feito a dois funciona melhor; o curso pede o
  levantamento de dívidas e a lista da vida ideal em conjunto [C:2.1][C:2.4]. Se só um
  participa, registre isso como lacuna de diagnóstico.
- **Renda baixa muda a conversa.** Perto de um salário mínimo, as lições de corte "não se
  aplicam a quem luta pela sobrevivência" [S:Q1QGjE4MoHQ]. O foco vira renda, reserva
  mínima e proteção de serviços essenciais.
- **Diga uma vez que é educacional.** Não é recomendação individual de investimento nos
  termos da CVM. Não repita o aviso a cada mensagem.

## Privacidade: o que pedir e onde guardar

**Nunca peça:** CPF, RG, número de conta ou cartão, senha, token, código de verificação,
foto de documento, extrato bancário completo com identificação, endereço.

**Pode pedir:** valores agregados (renda, custo por categoria, saldo de cada dívida, taxa,
parcela), tipo de vínculo de trabalho, número e idade dos dependentes, tipo de bem e valor
estimado, prazos e objetivos.

**Onde guardar o diagnóstico, se a pessoa quiser registrá-lo:**

- num diretório privado da própria máquina, fora de qualquer repositório git, por exemplo
  `~/financas/diagnostico-AAAA-MM.md` ou uma planilha local;
- nunca em repositório público, gist, issue, comentário de PR, nota compartilhada ou commit,
  nem neste repositório de dotfiles;
- se `~/financas/` estiver dentro de um repositório, confirme que ele é privado e que o
  diretório está no `.gitignore` antes de gravar;
- prefira nomes de categoria a nomes de credor ou de pessoa quando o arquivo puder ser
  visto por terceiros.

Ao gravar qualquer arquivo, diga o caminho completo e lembre que ele contém dados
sensíveis da família.

## Ordem dos blocos

A ordem vai do que pode explodir já ao que é estratégico. Ela segue a escada de prioridades
(`ordem-de-prioridades.md`):

1. Renda e estabilidade.
2. Dependentes.
3. Dívidas.
4. Reserva.
5. Proteção (seguros, plano de saúde).
6. Fluxo do mês e custo fixo.
7. Patrimônio.
8. Objetivos e metas.
9. Casal.
10. Filhos.
11. Autônomo e negócio (se houver).
12. Investimentos atuais e comportamento.

Se um sinal de urgência aparecer no bloco 3, trate-o antes de seguir para o 4.

## Roteiro de perguntas por bloco

As perguntas consolidam as listas das sínteses; as fontes estão ao lado das que vêm de um
método específico.

### 1. Renda e estrutura

1. Qual a renda líquida mensal de cada um, somando todos que contribuem com a casa?
   [S:dtQqBIvg7H0]
2. A renda é estável (CLT, servidor, aposentado) ou variável (autônomo, PJ, comissão)? Qual
   foi o pior mês dos últimos 12? [S:zw57gquMkUg]
3. Quanto da renda é recorrente e quanto é pontual (bônus, projeto, comissão)? [C:Hangout 01]
4. Há uma segunda fonte de renda independente?
5. A profissão de cada um é escassa ou abundante na cidade onde vivem?
6. Quanto vale de fato uma hora de trabalho de cada um, contando deslocamento e o tempo
   ligado ao trabalho? [C:2.2]
7. Nos últimos dois aumentos, o que aconteceu com o aporte e com o custo de vida?
   [S:W37BvoRWj-E][C:2.2]
8. Qual a idade de cada um e quando pretendem parar de trabalhar?
9. Cada um contribui ao INSS ou a regime próprio, inclusive o autônomo, o PJ e o MEI? Há
    carência cumprida para benefício por incapacidade e pensão por morte?

### 2. Dependentes

10. Quantas pessoas dependem dessa renda? Há dependente com doença ou necessidade especial?
11. Vocês ajudam pais ou outros parentes todo mês?

### 3. Dívidas

12. Há dívida rolando: rotativo, cheque especial, empréstimo pessoal, consignado, carnê,
    parcelado com juros, dívida com parente? [A:3ALU1Ie-M2I]
13. Para cada dívida: credor, valor atualizado (quanto custa quitar hoje), CET ou taxa,
    parcela e parcelas restantes. O credor é obrigado a informar o CET e o valor atualizado
    [C:2.1].
14. As prestações somadas passam de 30% da renda média? Alguma está atrasada, não cabe no
    mês ou é paga só no mínimo? [C:2.6]
15. Já houve renegociação? Ela baixou o CET e o saldo total, ou só a parcela? [C:2.1]
16. Quanto da renda dos próximos meses já está comprometido com parcelas, inclusive sem
    juros?
17. Algum bem foi dado em garantia (carro, imóvel)?

### 4. Reserva

18. Se a renda parasse hoje, quantos meses vocês vivem sem vender nada? [S:buQETiJthQ4]
    [C:Hangout 01]
19. Existe reserva? Quanto, onde, e em quantos meses do custo essencial isso se traduz?
20. Dá para sacar parte dela num domingo, sem celular?
21. Vocês contam com FGTS, limite do cartão ou cheque especial como reserva?
22. A reserva foi reposta depois da última vez que foi usada? [C:Hangout 07]
23. Viagem, Natal e carro novo saem da reserva ou de uma poupança própria? [C:Hangout 04]

### 5. Proteção

24. Se a principal renda parasse amanhã por morte ou invalidez, por quanto tempo a família
    se sustentaria?
25. Há seguro de vida? É temporário ou "vida inteira"? Quanto custa perto do aporte mensal?
26. A cobertura de invalidez tem capital maior que a de morte?
27. Quanto o plano de saúde pesa na renda? Os pais idosos estão cobertos?
28. O carro e a casa têm seguro?

O dimensionamento fica em `protecao-familiar-seguros`; aqui só se registra a lacuna.

### 6. Fluxo do mês e custo fixo

29. Com o extrato na mão, quanto entrou e quanto saiu no mês passado?
30. Vocês já registraram todos os gastos por 3 meses seguidos? Quando foi a última vez, e a
    vida mudou desde então? [C:2.3]
31. Quais são os 5 ou 6 maiores gastos fixos e que fração da renda eles levam?
    [S:lKgXYBNnOb8][S:17M_jUr4PvM]
32. Que despesas anuais existem (IPVA, IPTU, matrícula, material, seguros) e estão sendo
    provisionadas?
33. Quanto investem por mês, em que dia e de que forma: automático ou "o que sobra"?
    [S:iwPxSLJFB1Q][C:9.3]
34. Quantos bancos, cartões e apps usam? Algum cartão tem anuidade?
35. A fatura do cartão é lida compra por compra, ou como um gasto só? [C:2.6]
36. Quanto do orçamento atual é sustentável por 5 anos sem sensação de privação?
    [S:zw57gquMkUg]

### 7. Patrimônio

37. Qual é o patrimônio líquido de hoje (ativos menos todas as dívidas)? [C:2.3]
38. Há patrimônio parado (imóvel, terra, herança) que só gera custo e poderia financiar um
    objetivo? [S:dcoOLFWnM2M]
39. Há algum bem de status que vocês se recusam a vender mesmo com dívida cara? [C:2.1]

### 8. Objetivos e metas

40. O que querem que o dinheiro compre (tempo, liberdade, um bem, segurança dos filhos),
    com valor e data? [S:iwPxSLJFB1Q][S:TDxHCggWZJI]
41. Por que o dinheiro é importante para vocês, e os gastos atuais refletem isso? [C:2.4]
42. Quanto custaria por mês manter a vida que querem daqui a 10 anos, contando a
    manutenção dos sonhos e os filhos? Que renda e que patrimônio isso exige? [C:2.4]
43. As metas estão escritas? Alguém de fora acompanha o progresso? [C:2.4]
44. Cada objetivo com data em até 5 anos está em renda fixa com prazo compatível, ou há
    dinheiro de curto prazo em renda variável? [C:9.1]
45. A renda atual alcança esse objetivo no prazo, ou o gargalo é carreira? Quando testaram
    o valor de mercado pela última vez? [A:2vtLZcFFMKM][A:NHGUx1W8h5U]

### 9. Casal

46. Cada um conhece a renda, as dívidas e os investimentos do outro? Quem tem as senhas e o
    controle das contas? [S:f-XOTklJZ5k][A:en_pkEBcerw]
47. Como as contas são divididas, e isso foi combinado ou só aconteceu?
48. Qual o regime de bens? A união estável está registrada? Há pacto?
49. Alguém parou ou vai parar de trabalhar? Essa pessoa tem renda, reserva e previdência
    próprias?
50. Que sonhos com dinheiro são comuns e quais são individuais?
51. Há casamento, festa ou mudança de cidade à vista? Como seriam pagos?

A mecânica do acordo do casal fica em `orcamento-familiar`.

### 10. Filhos

52. Querem filhos? Quantos, quando, e quem cuidaria deles?
53. Que escola e que plano de saúde imaginam? A poupança dos filhos está no nome de quem?
54. Algum gasto existe para acompanhar alguém: escola dos filhos, condomínio, carro, viagens
    do grupo? [S:dtQqBIvg7H0][S:XBd0rbIpST8]

### 11. Autônomo e negócio

55. A empresa tem conta, cartão e reserva próprios, separados dos da família? [C:7.3]
56. Existe pró-labore fixo, ou a família vive do que sobra no caixa? [C:Hangout 11]
57. Se o negócio parasse de faturar, quantos meses de fôlego a reserva pessoal daria?
58. Se pensam em empreender: qual a pior consequência possível, quanto perdem no teste e
    quanto o negócio já rende em proporção ao salário? [C:3.3][C:Hangout 04]

O aprofundamento fica em `aumento-de-renda`.

### 12. Investimentos atuais e comportamento

59. Como chegaram a cada ativo da carteira? Conseguem explicar cada um sem citar outra
    pessoa? [S:6fpFAXp9qQ4]
60. Como o assessor ou o gerente é remunerado? Há COE, fundos com taxa alta ou fundos de
    fundos? [S:9jxBSpUd694][C:Hangout 12]
61. Há previdência ou fundo contratado? Quais as taxas, em que aplica e como rendeu desde o
    início contra o CDI? [C:Hangout 03][C:Hangout 13]
62. Uma queda de 50% na renda variável faria vocês venderem? Que nota de 0 a 10 dariam à
    própria tolerância, e ela foi medida logo depois de uma alta ou de uma queda?
    [S:taOatDjO5Nk][C:9.4]
63. Existe uma estratégia escrita com alocação-alvo e regra de rebalanceamento? A última
    mudança de carteira veio de uma necessidade ou de uma notícia? [C:9.6][C:9.5]
64. Qual o retorno real líquido da carteira nos últimos anos: mais de 6%, de 3% a 6%, ou
    menos de 3%? [C:Hangout 03]
65. Alguém da casa aposta, faz day trade ou participa de "investimento" fora de instituição
    autorizada? Já consultaram a empresa na CVM? [A:isyBzGUJNPA][C:Hangout 09]
66. Os hobbies da família custam dinheiro? Qual foi a última compra grande por impulso, e
    ela teria passado por 30 dias de espera? [C:3.2]
67. Quem do círculo de vocês pede dinheiro emprestado ou pressiona o padrão de vida?
68. Há dinheiro guardado "para oportunidades" sem destino definido? [C:Hangout 14]

## Sinais de urgência que interrompem a entrevista

| Sinal | Ação imediata | Skill |
|---|---|---|
| Rotativo do cartão, cheque especial ou empréstimo pessoal rolando | parar novos parcelamentos; mapear; buscar troca por crédito mais barato ou portabilidade | `quitacao-dividas` |
| Parcelas que não cabem no fluxo (déficit, atraso, rolagem) ou só o mínimo do cartão | dívida fora de controle; prioridade absoluta [C:2.6]. Prestações acima de 30% da renda média sem atraso são alerta: mapear com CET; financiamento imobiliário em dia não vira prioridade de quitação | `quitacao-dividas` |
| Conta essencial (luz, água, aluguel) prestes a ser cortada | renegociar antes de atrasar; serviços essenciais antes de credores sem garantia | `quitacao-dividas` |
| Retorno "garantido" muito acima do CDI fora de instituição autorizada, dinheiro enviado a terceiro, ganho por indicação | não aportar mais, não trazer parentes, pedir saída | `golpes-e-ofertas-suspeitas` |
| Aposta compulsiva ou escondida | tratar como vício; proteger o patrimônio comum; apoio profissional | `orcamento-familiar` + ajuda profissional |
| Cônjuge sem acesso a informação, bens escondidos, controle unilateral | violência patrimonial é conceito jurídico; orientação jurídica | advogado de família |
| Dependentes sem nenhuma proteção e renda única | registrar como prioridade logo após dívida cara e reserva mínima (exceção em `ordem-de-prioridades.md`) | `protecao-familiar-seguros` |

## Ficha-resumo da família

Modelo para a devolutiva e para guardar em `~/financas/` (fora de git). Só valores
agregados.

```markdown
# Diagnóstico — AAAA-MM-DD
## Renda
- Renda líquida mensal total: R$
- Tipo de renda (estável/variável) e pior mês: 
- Dependentes: 
## Dívidas
| Origem | Credor (categoria) | Valor atualizado | CET a.a. | Parcela | Restantes |
- Comprometimento (prestações ÷ renda): %
## Reserva e proteção
- Reserva: R$ — fôlego: meses do custo essencial
- Seguro de vida/invalidez, plano de saúde: 
## Fluxo
- Custo fixo: R$ (% da renda) — despesas anuais/12: R$
- Aporte mensal: R$ (% da renda) — automático? 
## Patrimônio
- Ativos: R$ — Passivos: R$ — Patrimônio líquido: R$
## Metas
- Custo de vida desejado + manutenção dos sonhos: R$/mês
- Renda-alvo (4×): R$ — Patrimônio-alvo (÷6% / ÷4%): R$
## Degrau atual e próxima ação
- Degrau: 
- Próxima ação, prazo, skill responsável: 
- Próximo diagnóstico: 
```

## Devolutiva

A resposta final do diagnóstico tem quatro partes, nesta ordem:

1. **Onde a família está na escada** (dívida cara, reserva, proteção, investir,
   independência), com o motivo em uma frase.
2. **Três números:** fôlego em meses, comprometimento com dívidas (%), taxa de aporte (%).
3. **A próxima ação**, concreta e com prazo ("transferir R$ X no dia do salário a partir
   do próximo mês", "levantar CET e saldo das três dívidas até sexta").
4. **A skill que assume a próxima etapa**, e o que ela vai precisar.

## Quando encaminhar a um profissional

- **Advogado, Defensoria Pública ou Procon:** superendividamento com processo, execução ou
  penhora; repactuação judicial; qualquer ideia de suspender pagamentos de propósito;
  cobrança abusiva; dívida prescrita sendo cobrada.
- **Advogado de família ou sucessões:** regime de bens, pacto antenupcial, união estável,
  divórcio e partilha, inventário, testamento, holding, guarda e pensão.
- **Contador:** ganho de capital relevante, investimentos no exterior, carnê-leão, MEI ou
  empresa, escolha de regime tributário, CLT × PJ com números reais.
- **Planejador financeiro certificado (CFP) remunerado por honorário fixo:** patrimônio
  grande, herança, sucessão, previdência complexa, família que quer delegar. Pergunte como
  ele é remunerado antes de contratar [C:9.1].
- **Saúde:** aposta compulsiva, depressão ou ansiedade ligadas a dinheiro (CVV 188, CAPS,
  psicólogo). O vídeo sobre o tema trata ludopatia como transtorno tratável [A:en_pkEBcerw].
