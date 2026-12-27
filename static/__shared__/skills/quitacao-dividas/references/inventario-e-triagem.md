# Inventário, classificação e triagem das dívidas

Como medir a dívida antes de decidir qualquer coisa: o mapa completo, as contas que saem
dele, a classificação por gravidade e a triagem entre pagável e impagável. Fontes: vídeos
do Investidor Sardinha [S:id], AUVP [A:id] e o curso Mestres do Capitalismo [C:aula].

## Sumário

1. Por que medir primeiro
2. Onde achar todas as dívidas
3. O mapa: colunas obrigatórias
4. Contas que saem do mapa (modelo MC1 do curso)
5. Classificação por gravidade
6. Regime: sob controle ou descontrolado
7. Triagem pagável x impagável
8. Diagnóstico financeiro mais amplo (quando o mapa não basta)
9. Perguntas de diagnóstico
10. Erros comuns no inventário

## 1. Por que medir primeiro

- Não se gerencia dívida que não se mediu. O curso relata famílias de renda alta (R$ 20 a
  30 mil por mês) que desconheciam quase R$ 1 milhão em dívidas e ainda queriam investir
  (caso "Laura": renda de cerca de R$ 24-25 mil, dívida perto de R$ 944 mil, R$ 50-60 mil
  guardados) [C:2.1] [C:2.2]. Renda alta não protege.
- Quem entende o conceito e nunca faz o mapa não sai do lugar: o erro mais comum é pular o
  exercício [C:2.3].
- O mapa é também o dossiê da renegociação (ver `renegociacao-com-credores.md`).

## 2. Onde achar todas as dívidas

- **Levantamento em família**, com o cônjuge junto: tudo que se paga todo mês a banco,
  financeira ou pessoa (casa, casa de praia, carro, empréstimo pessoal, cartão, cheque
  especial, parentes) [C:2.1].
- **Consolidar num lugar só** (planilha ou app; o curso considera os dois equivalentes)
  [C:2.6].
- **Consultas externas** para dívidas esquecidas: Serasa, SPC e o Registrato do BCB, que lista
  operações de crédito em nome do CPF [S:eTN90061mwI] [S:EahzFpCcTr8].
- **O que entra:** faturas fechadas, parcelas futuras do cartão (inclusive o "sem juros"),
  saldos de financiamento, empréstimos, consignado, contas fechadas não pagas, dívida com
  parentes. **O que não entra:** a conta do mês ainda não fechada [S:eTN90061mwI].
- Sinal de véspera de endividamento: parcelas futuras do cartão maiores que o saldo
  disponível [S:bN-5kEhD5wc].

## 3. O mapa: colunas obrigatórias

As seis colunas do curso [C:2.1] [C:2.6], mais três da leitura de especialista:

| Coluna | O que registrar | Por quê |
|---|---|---|
| Origem | imobiliária, veículo, CDC, crédito pessoal, cheque especial, cartão, familiares | agrupa e mostra a causa |
| Credor | banco, financeira, pessoa | define com quem negociar |
| Valor atualizado | quanto custa quitar **hoje** (não a soma das parcelas futuras) | é a base de qualquer acordo |
| CET anual | juros + IOF + seguros + tarifas | única taxa comparável |
| Prestação mensal | valor atual | entra no comprometimento |
| Prestações restantes | número | mostra o horizonte |
| Cresce ou travada? | rotativo e cheque especial crescem; financiamento e consignado são travados | define a urgência |
| Garantia | bem alienado, FGTS, desconto em folha, nenhuma | define o risco de perder o bem |
| Dias de atraso | 0 se em dia | elegibilidade a programas e risco jurídico |

O credor é obrigado a fornecer valor atualizado e CET [C:2.1]. Para estimar o juro mensal
efetivo quando o credor demora: (parcela − amortização) ÷ saldo devedor, ou a Calculadora do
Cidadão do BCB [A:x34UK8AcKD0] [S:oEbCFvbbXLE].

Para o script `quitacao_dividas.py`, cada linha vira `{nome, saldo, juros_mensal_pct,
parcela_minima}` com o valor atualizado em `saldo` e a taxa **mensal efetiva** (não anual)
em `juros_mensal_pct`. Taxa anual para mensal: (1 + anual)^(1/12) − 1.

## 4. Contas que saem do mapa (modelo MC1 do curso)

Descrição em palavras da aba de mapeamento da "Planilha de Diagnóstico Financeiro" [C:2.6];
a planilha não é reproduzida.

- endividamento total = soma dos valores atualizados;
- CET ponderado = soma de (CET × valor atualizado) ÷ endividamento total;
- prestação total = soma das prestações;
- comprometimento = prestação total ÷ receita média mensal (digitada à mão; use a média, não
  o melhor mês);
- diagnóstico = "fora de controle" se o comprometimento passar de 30%, senão "sob controle".

**Leitura de especialista.** O CET ponderado é o número que falta na maioria dos mapas: mostra
quanto custa o endividamento como um todo e quanto a renegociação precisa baixar. A planilha
ordena por custo, mas não sozinha; ordene à mão pelo CET e pese também a garantia (risco de
perder o bem) e o risco físico do agiota, que a planilha ignora.

## 5. Classificação por gravidade

Ordem pela velocidade com que a dívida cresce e pelo dano que causa, não pelo tamanho
[S:eTN90061mwI] [S:EahzFpCcTr8] [S:i4vfcCxp9I8] [C:2.1]:

- **Gravíssima:** agiota (risco físico), cheque especial, rotativo do cartão, carnê de
  varejo com juro alto. Crescem por juro composto.
- **Média:** consignado (travado ao salário, mas vira bola de neve se o emprego acaba) e
  crédito pessoal.
- **Baixa:** financiamento de imóvel e de carro (saldo travado, juro menor), dívida com
  parente.

Ajustes: dívida com **bem em garantia** sobe na fila entre as atrasadas, porque é nela que o
processo e a retomada do bem são mais prováveis [C:2.1] [S:jRyY2sQeE24]. Cheque especial
usado todo mês é gravíssimo, não extensão do salário [C:2.1].

## 6. Regime: sob controle ou descontrolado

- **Sob controle:** as prestações cabem e somam até 30% da receita média [C:2.1] [C:2.6].
- **Descontrolado:** prestações acima de 30%; ou parcelas somadas maiores que a renda (exemplo
  do curso: R$ 5 mil de parcelas para R$ 4 mil de renda); ou paga-se só o mínimo do cartão
  [C:2.1] [C:2.6].

O regime escolhe o ramo do procedimento: sob controle → renegociar e eliminar;
descontrolado → triagem de capacidade e caminhos formais antes de qualquer outra coisa.

## 7. Triagem pagável x impagável

Some as parcelas que um acordo exigiria e compare com a renda líquida [S:i4vfcCxp9I8]:

- até cerca de 15 a 25% da renda: **pagável**;
- de 25% a 30%: **zona de alerta**; renegocie antes de assumir mais;
- acima de cerca de 30%: **impagável na prática** sem reestruturação.

Na conta da triagem entram só as dívidas de consumo; financiamento com garantia (imóvel,
carro) fica fora da soma, mas pesa no teste do básico abaixo. O comprometimento total da
seção 6 é o alarme; a triagem mede a capacidade de pagar a dívida de consumo. Financiamento
imobiliário alto sozinho não torna a dívida de consumo impagável: trate-o em
`moradia-e-financiamento`.

Faixas são heurísticas do autor, não norma; convergem com o corte de 30% do curso [C:2.6].
Teste do básico: depois das parcelas possíveis, sobra o necessário para moradia, comida e
saúde? Use o orçamento real para a triagem.

Teste complementar com base legal: o parâmetro do superendividamento é o mínimo existencial do
Decreto 11.150/2022, R$ 600 por mês (verificado em 2026-12-27 — reverificar via
`regras-financeiras-vigentes-br`), com o consignado no cálculo. É bem menor que o custo real de
vida da família; use o R$ 600 só para explicar o critério legal (ver
`inadimplencia-e-protecao-legal.md`). A análise do caso concreto fica com Procon, Defensoria ou
advogado.

**Renda baixa (perto do salário mínimo):** os tetos percentuais não se aplicam, porque o básico
já consome 60 a 80% da renda [S:3qA7wpJVazE] [S:L77tVt9aqTA] [A:8CitXBnyi3M]. A prioridade é
renda (skill `aumento-de-renda`) e caminhos formais.

**Autônomo e renda variável:** use a média dos últimos 12 meses, ou o pior mês, como receita
de referência [S:L77tVt9aqTA] [C:Hangout 01].

## 8. Diagnóstico financeiro mais amplo (quando o mapa não basta)

Quando a família não sabe quanto ganha, quanto gasta por categoria e qual o patrimônio
líquido, o mapa de dívidas é só a parte 2 do diagnóstico em 7 partes do curso [C:2.6]
[C:2.3]: plano de contas, mapa de dívidas, comprometimento, registro diário por 3 meses,
análise do padrão, orçamento, balanço patrimonial e metas. O procedimento completo é da skill
`financas-diagnostico-familiar` e o orçamento da `orcamento-familiar`. Para quitar dívidas,
basta daqui: o mapa, o comprometimento e um resultado mensal confiável (quanto sobra de verdade
para atacar a dívida).

Regra de lançamento que afeta a dívida: compras do cartão entram uma a uma na categoria; o
pagamento da fatura entra como transferência entre contas, para não contar duas vezes
[C:2.6].

## 9. Perguntas de diagnóstico

1. Todas as dívidas: credor, valor atualizado para quitar hoje, CET anual, parcela, parcelas
   restantes, dias de atraso e garantia (bem alienado, FGTS, folha). O levantamento foi feito
   com o cônjuge junto?
2. Quanto da renda líquida vai hoje para parcelas, incluindo as compras parceladas no cartão?
   Passa de 30%?
3. Qual o CET médio ponderado?
4. Há rotativo, cheque especial, agiota ou carnê em aberto? Desde quando? O cheque especial é
   usado todo mês?
5. O salário cai no mesmo banco de algum credor?
6. Quantas dívidas têm valor original abaixo de R$ 10 mil e atraso de mais de 720 e menos de
   1.645 dias em 25/09/2026 (candidatas ao Desenrola 3.0; verificado em 2026-12-27 —
   reverificar via `regras-financeiras-vigentes-br`)?
7. Somando as parcelas possíveis de acordo, sobra o mínimo para viver? Já se avaliou a
   repactuação por superendividamento?
8. Já houve proposta de renegociação? Baixava o CET e o saldo, ou só a parcela?
9. O nome está negativado? Há financiamento imobiliário planejado para os próximos 5 anos?
10. Se pensa em suspender pagamentos: a dívida é impagável pela triagem, a decisão é de
    boa-fé, e o dinheiro liberado será poupado?
11. Quais bens poderiam ser vendidos (carro, imóvel de lazer, objetos parados)? Há algum bem
    de status que a família se recusa a vender?
12. Há renda extra ou negócio paralelo? O dinheiro dele vai para a dívida ou para o negócio?
13. O que causou a dívida: perda de renda, saúde, impulso, padrão acima da renda, empréstimo a
    terceiros, golpe ou pirâmide? Quem decide os gastos e conversa sobre dinheiro em casa?
14. Há reserva, mesmo pequena? Ela é separada do dinheiro dos objetivos?
15. Há registro de entradas e saídas dos últimos 3 meses? Qual o resultado mensal antes de
    qualquer aporte?
16. Alguém ofereceu consignado com FGTS, "limpa nome" pago ou ganho rápido garantido?

A pergunta 13 decide se a dívida volta: renegociar sem tratar a causa leva à reincidência
[S:eTN90061mwI] [S:_Ca_e600CfI]. Se a causa for golpe, acione `golpes-e-ofertas-suspeitas`.

## 10. Erros comuns no inventário

- Não saber o tamanho da própria dívida, ou não contar as parcelas futuras do cartão
  [S:EahzFpCcTr8] [S:dRAWucwC2fA] [C:2.1].
- Usar a soma das parcelas futuras em vez do valor atualizado [C:2.1].
- Comparar dívidas por parcela ou taxa nominal, e não pelo CET [S:KXz3eA1bqIk].
- Achar que só quem ganha pouco se endivida [C:2.1] [A:fztNSU1GNWs].
- Lançar a fatura do cartão como gasto único, escondendo para onde foi o dinheiro [C:2.6].
- Esquecer despesas anuais (IPVA, matrícula), que geram o déficit que vira dívida
  [A:fztNSU1GNWs] [C:2.6].
- Microcontabilidade ansiosa de centavos enquanto as decisões grandes ficam sem conta; o
  controle leva 10 a 20 minutos por semana [S:E7sWXfMB4Lk] [C:2.3] [C:2.6].
- Esconder dívida do parceiro [A:cX2tjuL2W64] [A:wWAgXWASJC4].
