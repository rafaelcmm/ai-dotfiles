# Fluxo de caixa, registro de gastos e auditoria do orçamento

Como medir para onde o dinheiro vai, montar o orçamento a partir do histórico e auditar um orçamento existente. Citações: [S:id] Sardinha, [A:id] AUVP, [C:aula] curso. O mapa de dívidas e o balanço patrimonial completos pertencem a `financas-diagnostico-familiar` e `quitacao-dividas`; aqui entram como interface.

## Sumário
1. Por que medir antes de otimizar
2. Registro de 3 meses (procedimento canônico do curso)
3. Mecânica de lançamento: cartão, aportes, transferências
4. Modelo da planilha de fluxo de caixa (descrito em palavras)
5. Desafio de 15 dias (organização do zero, Sardinha)
6. Qual usar: registro de 3 meses × desafio × controle por categoria
7. Procedimento de auditoria de um orçamento existente
8. Erros de operação e erros comuns
9. Ressalvas

## 1. Por que medir antes de otimizar

Quase todo mundo erra a própria estimativa de gasto por categoria e não conhece o próprio patrimônio líquido. O curso exige um registro completo de **3 meses seguidos** antes de qualquer conclusão, repetido uma vez por ano (ou a cada 1,5-2 anos) e sempre que a vida muda: casamento, filho, casa nova, demissão, negócio [C:2.3] [C:3.2] [C:Hangout 01]. Segundo o curso, a ferramenta é auxiliar: app ou planilha própria servem, desde que deem clareza [C:2.6]; num hangout, a planilha própria é preferida pela flexibilidade [C:Hangout 01]. O melhor instrumento é o que a família usa por 3 meses sem abandonar.

## 2. Registro de 3 meses (procedimento canônico do curso)

Partes do "diagnóstico em 7 partes" que pertencem ao orçamento [C:2.3] [C:2.6]:

**Entrada:** todas as contas, cartões e dinheiro vivo da família; 3 meses de disciplina.

0. **Plano de contas.** Cadastre contas movimentadas (bancos, cartões, dinheiro) e use categorias gerenciais fixas: receitas, outras entradas, investimentos, alimentação, transporte, saúde e bem-estar, lazer, educação, habitação, demais despesas.
1. **Mapa de dívidas** (interface): origem, credor, valor atualizado, CET, prestação, prestações restantes; prestações acima de 30% da receita média = fora de controle. Procedimento completo em `quitacao-dividas`.
2. **Registro diário** de toda entrada (positiva) e saída (negativa) por **no mínimo 3 meses**: data, categoria, fixo ou variável, observação, conta.
3. **Análise do padrão:** totais por categoria e mês, total fixo × variável, saldos por conta e dois resultados — **antes dos investimentos** (capacidade de poupança) e **depois** deles. Meça os maiores gastos em horas de trabalho (`tempo-como-custo.md`). É aqui que aparece o custo real do carro (combustível + IPVA + seguro) [C:2.6].
4. **Orçamento:** ao lado de cada mês realizado, quanto cada categoria deve receber no mês seguinte, partindo da média do histórico [C:2.3].
5. **Balanço patrimonial** (interface): ativos menos passivos; bens que só geram despesa podem ser zerados numa leitura conservadora [C:2.6]. Ver `financas-diagnostico-familiar`.
6. **Vida ideal:** objetivos com custo **mensal de manutenção** (anuais ÷ 12) somados ao custo de vida atual (`despesas-anuais-e-objetivos.md`).
7. **Metas:** meta de renda ativa e patrimônio para viver de renda (`despesas-anuais-e-objetivos.md`, seção 5; número de IF em `independencia-financeira`).

**Saída:** padrão de gasto real por categoria, capacidade de poupança, comprometimento com dívidas e um orçamento com destino para cada real.

**Ritmo:** 10-20 minutos por semana [C:2.3]. Esquecer um gasto pequeno é aceitável; deixar um grupo inteiro de gastos de fora não é [C:2.6].

## 3. Mecânica de lançamento

- **Fatura do cartão:** cada compra é lançada na própria categoria, com o cartão como conta movimentada; o pagamento da fatura é transferência entre contas (as duas pernas somam zero). A fatura como gasto único esconde para onde o dinheiro foi e conta o gasto duas vezes [C:2.6] [S:7jge_ro0l-0].
- **Aporte em investimento:** saída na categoria investimentos.
- **Receitas, transferências e aportes** nunca são marcados como fixo ou variável; a classificação vale só para despesas.
- **Despesas anuais** (IPVA, IPTU, seguro, matrícula): lance a provisão mensal (anual ÷ 12), senão o déficit aparece "do nada" no mês do vencimento [A:fztNSU1GNWs] [C:2.6].
- **Parcelas sem juros:** entram como custo fixo do mês até a última parcela [S:OvQgEfqAgXc] [C:Hangout 02].
- Dinheiro vivo e Pix entre contas da família precisam de lançamento manual; o extrato não os classifica.

## 4. Modelo da planilha de fluxo de caixa [C:2.6]

Descrição em palavras; o arquivo do curso não é reproduzido.

- **Diário:** cada lançamento com data, valor (+ entrada, − saída), categoria, fixo/variável, observação e conta.
- **Fluxo de caixa do ano escolhido:**
  - cada célula soma os lançamentos daquela categoria dentro do intervalo de datas do mês;
  - coluna de orçamento digitada ao lado de cada mês realizado;
  - subtotais por grupo;
  - resultado antes dos investimentos = todos os grupos exceto investimentos;
  - resultado líquido = incluindo investimentos;
  - totais fixo e variável pela coluna de classificação;
  - saldo final de cada conta = saldo inicial (digitado no primeiro mês) + lançamentos da conta no mês.
- **Saídas:** quanto sobra de verdade, para onde vai o dinheiro, orçado × realizado.
- **Leitura de especialista:** a planilha não alerta categoria estourada nem converte anuais em mensais; faça isso à mão (coluna de provisão) e marque em vermelho categoria acima do teto.

## 5. Desafio de 15 dias (organização do zero, Sardinha) [S:hORJvcWlJi8]

**Entrada:** extratos, faturas e boletos dos últimos 3 meses.

- **Dias 1-3:** entradas, saídas e os 3 maiores gastos fora do custo fixo. Mapa de dívidas por taxa (parcelado "sem juros" e financiamento também entram). Classificação em essencial, importante e supérfluo.
- **Dias 4-5:** corte de pelo menos 2 supérfluos recorrentes. Ligação aos 2 credores de juro mais alto, só anotando as propostas.
- **Dias 6-8:** orçamento base zero do mês seguinte (50/30/20 como rampa, depois o método por categorias). Automação de débitos e aportes. Reserva inicial de 1 mês, com prazo para chegar a 6 (`reserva-emergencia`).
- **Dias 9-12:** um dia de gasto zero anotando cada impulso. Três ideias de renda extra. Regra das 72 horas para compras acima de 2% da renda. Estudo de juros compostos e custo de oportunidade.
- **Dias 13-15:** conversa com quem divide os gastos. Comparação com o dia 1. Rotina fixa: 15 min por semana, 1 h no primeiro dia do mês, meta de 90 dias.

## 6. Qual usar

| Situação | Ferramenta |
|---|---|
| Nunca mediu, ou não confia no resultado | registro de 3 meses |
| Mudança de fase (casamento, filho, mudança, demissão, negócio) | refazer o registro de 3 meses |
| Antes de fixar tetos por categoria ou de um plano de longo prazo | registro de 3 meses (tetos partem de dados) |
| Há extratos de 3 meses e é preciso agir em dias | desafio de 15 dias |
| Crise aguda | desafio + cortes de crise (`deficit-e-cortes-de-crise.md`); registro completo depois |
| Manutenção mensal | controle por categoria, semanal ou quinzenal |

O desafio reconstrói o passado pelos extratos; o registro do curso mede o presente e é mais fiel para dinheiro vivo e Pix.

**Leitura de especialista:** o registro e o orçamento por categorias não competem: o primeiro mede, o segundo controla. A combinação robusta usa os 3 meses para calibrar os tetos e o controle por categoria para mantê-los. O curso dispensa o registro contínuo na pessoa física (só a empresa registra tudo) [C:7.1] [C:7.3]; essa dispensa só vale se os tetos continuarem acompanhados, senão o padrão deriva entre um diagnóstico e outro.

## 7. Procedimento de auditoria de um orçamento existente

Para "meu orçamento não fecha", "todo mês falta dinheiro", "revisa minha planilha".

1. **Integridade:** todas as contas, cartões e dinheiro vivo estão no registro? Fatura lançada compra a compra? Saldos iniciais digitados? Nenhum grupo inteiro de gastos fora?
2. **Anuais rateados:** liste IPVA, IPTU, seguros, matrícula, material, Natal, viagens, presentes, revisão do carro; some ÷ 12. No caso "Eduardo e Mônica" as anuais escondiam ~R$ 10 mil por mês [A:fztNSU1GNWs].
3. **Parcelas futuras:** some as parcelas sem juros em aberto e as dos próximos meses. Se as parcelas futuras do cartão passam do saldo disponível, é véspera de endividamento [S:bN-5kEhD5wc]; se chegam a ~30% da renda, o variável virou fixo [A:fztNSU1GNWs].
4. **Teste do custo fixo** (`metodos-de-orcamento.md`, seção 5): fixo ÷ renda líquida; alarme acima de 40%; moradia acima de 40% pede dividir casa ou mudar de cidade [S:VP8R87j8T44] [S:7jge_ro0l-0].
5. **Pague-se primeiro:** o aporte sai no dia do salário, automático? Qual percentual?
6. **Prazeres ≥ 5%** e conhecimento existem? Coluna zerada prevê abandono [S:oLMxWL2w5PY].
7. **Os seis maiores gastos** (~80% das despesas) primeiro; o cafezinho por último [S:lKgXYBNnOb8].
8. **Assinaturas e tarifas:** extrato de 90 dias; cancele o que não usa [S:oEbCFvbbXLE] [S:uAQHF18q39o].
9. **Reserva separada dos objetivos:** viagem e Natal saindo da reserva indicam objetivo sem poupança própria [C:Hangout 04].
10. **Diagnóstico de causa:** se o déficit se repete, procure no custo fixo e nas anuais não rateadas [A:fztNSU1GNWs]; se é renda baixa, o problema é renda (`aumento-de-renda`); se é comportamento (impulso, status), `compras-grandes-e-impulso.md`.
11. **Saída:** lista ordenada de ajustes com impacto mensal em R$, começando pelo custo fixo.

## 8. Erros de operação e erros comuns

Operação da planilha [C:2.6]:
- digitar categoria fora da lista, o que impede a soma;
- apagar linhas ou sobrescrever fórmulas;
- escolher o ano errado e achar que os lançamentos sumiram;
- esquecer o saldo inicial de cada conta no primeiro mês.

Comuns:
- achar que sabe quanto gasta [C:2.3];
- entender o conceito e não fazer o mapeamento, ou só pensar sem escrever [C:2.3] [C:2.0];
- não refazer o diagnóstico depois de mudança grande de vida [C:2.3];
- lançar a fatura como gasto único [C:2.6];
- esquecer as despesas anuais [A:fztNSU1GNWs] [C:2.6];
- microcontabilidade ansiosa enquanto as decisões grandes ficam sem conta [S:E7sWXfMB4Lk] [C:2.6].

## 9. Ressalvas

- Os valores de exemplo da planilha do curso são fictícios [C:2.6].
- Dados da família (extratos, planilhas) ficam fora de repositório público; sugerir pasta privada local (ex.: `~/financas/`).
