# Provisionamento de despesas sazonais

Despesas previsíveis que não são mensais não são emergência: são promessas com data. Este
arquivo cobre como listá-las, ratear, onde guardar o provisionamento e como separá-lo da
reserva. O orçamento por categorias em que a coluna "metas" vive é de `orcamento-familiar`.

## Sumário

1. Princípio: o que se repete é promessa
2. Lista de partida
3. Procedimento de provisionamento
4. Onde guardar o dinheiro provisionado
5. Objetivos de curto prazo e "fundo de oportunidade"
6. Quem vive de renda: provisionamento anual
7. Relação com o dimensionamento da reserva
8. Erros comuns

## 1. Princípio: o que se repete é promessa

Viagem de fim de ano, IPVA, IPTU, matrícula e Natal são provisionados desde janeiro
[S:9AiKziP-JLg] [S:rilMuvFaIEQ]. O curso traça a mesma fronteira: promoção, viagem, curso e
presente de Natal são objetivos de curto prazo com poupança própria, nunca saque da reserva
[C:Hangout 04] [C:Hangout 07].

Por que importa: o caso "Eduardo e Mônica" da AUVP — família de patrimônio alto no vermelho
todo mês — tinha cerca de R$ 10 mil por mês escondidos em despesas anuais não rateadas
[A:fztNSU1GNWs]. Déficit recorrente costuma estar no custo fixo e nas anuais esquecidas.

## 2. Lista de partida

Síntese desta base; confirme com o extrato de 12 meses da própria família.

- **Impostos e taxas:** IPTU, IPVA, licenciamento, taxa de lixo; para autônomo, impostos do
  ano e eventual IR a pagar na declaração (regras em `ir-investimentos-pf`).
- **Escola:** matrícula, material, uniforme, rematrícula.
- **Carro:** seguro anual, revisões, troca de pneus por desgaste, documentação.
- **Casa:** manutenção preventiva, dedetização, pequenas reformas planejadas.
- **Saúde previsível:** check-up, dentista, óculos, vacinas, reajuste anual do plano.
- **Datas:** Natal, aniversários, Dia das Mães/Pais, festas de fim de ano.
- **Viagens e férias.**
- **Anuidades e assinaturas anuais**, renovação de seguros (vida, residencial).
- **Animais de estimação:** vacinas e veterinário de rotina.

## 3. Procedimento de provisionamento

1. **Levante as anuais pelo extrato e pelas faturas dos últimos 12 meses**, não de memória
   [C:2.3] [C:2.6].
2. **Some e divida por 12.** Lance o valor como saída mensal da categoria "metas" do
   orçamento [A:fztNSU1GNWs] [C:2.6]. No método por categorias, a coluna de metas é de cerca
   de 15% da renda (5-10% se apertado) [S:rilMuvFaIEQ].
3. **Transfira todo mês** para uma conta ou subconta separada da reserva, no dia do salário,
   junto com o aporte.
4. **Pague cada despesa dessa conta** quando vencer. O que sobrar no ano reduz o provisionamento
   do ano seguinte; o que faltar mostra a linha subestimada.
5. **Revise uma vez por ano** e sempre que a vida mudar (filho na escola, carro novo).

Desconto à vista (ex.: IPVA ou matrícula com 5% à vista contra parcelado) costuma valer
quando o provisionamento já existe; nunca tire da reserva para isso [C:Hangout 02].

## 4. Onde guardar o dinheiro provisionado

Pela regra de prazo do curso (fórmula 1-5-5+) [C:9.1] [C:9.3] [C:Bônus 9]:
- **até 12 meses:** só renda fixa pós-fixada com liquidez diária (Tesouro Selic, CDB de
  liquidez diária, fundo DI barato);
- **de 1 a 5 anos** (ex.: troca de carro daqui a 3 anos): renda fixa com vencimento casado
  com a data, sem renda variável nem multimercado; a escolha do título é de
  `renda-fixa-brasil`.

Dinheiro com data de uso, mesmo daqui a 10 anos, não vai para renda variável nem para título
que vença depois da data [S:yW8mYImpwM4]. Leitura de especialista: mantenha o
provisionamento num lugar distinto da reserva (outra subconta ou outro produto); misturados,
a reserva parece completa quando não está.

## 5. Objetivos de curto prazo e "fundo de oportunidade"

- Carro novo, curso, viagem grande, festa de casamento: objetivo de curto ou médio prazo com
  valor, data e aporte próprios; não saem da reserva [C:Hangout 04] [C:Hangout 07].
- **Fundo de oportunidade.** A AUVP aceita uma reserva de oportunidade [A:Cn1FvoDQ6ZM]; o
  curso rejeita dinheiro sem objetivo, que vira compra por impulso ou timing ruim no
  investimento [C:Hangout 14]. Leitura: se existir, tem regra escrita de uso e nunca sai da
  reserva de emergência.
- Encadear objetivos de curto prazo sem nunca começar o longo prazo é erro: o curso pede
  ~15% da renda para o longo prazo e os objetivos próximos financiados com o resto
  [C:Hangout 04] [C:Hangout 09].

## 6. Quem vive de renda: provisionamento anual

Método do canal para quem vive do patrimônio [S:G4ddGHcKjFI]; a sustentabilidade da
retirada é de `independencia-financeira`.

1. Custo real pelo extrato, por categoria.
2. Margens: custo mensal +10%, vezes 12, mais outros +10%. Esse é o orçamento do ano.
3. Teste: o patrimônio, a juro real conservador, cobre esse gasto com folga? Se não, corte
   antes de seguir.
4. Provisione o orçamento do ano em renda fixa curta com vencimentos escalonados; o consumo
   do mês fica no Tesouro Selic.
5. Todo dividendo, cupom e resgate completa primeiro a provisão; só o excedente é
   reinvestido.
6. Repita todo ano; o primeiro ano é o mais pesado.

Para essa família, a provisão do ano faz o papel de reserva de liquidez, e a reserva de
emergência separada cobre só o imprevisto (saúde, casa).

## 7. Relação com o dimensionamento da reserva

- Despesas anuais **essenciais** (IPTU, IPVA de carro indispensável, plano de saúde) entram
  no custo essencial pelo rateio mensal, porque a família as pagaria desempregada
  (`dimensionamento.md`).
- Despesas anuais de **conforto** (viagem, Natal generoso) ficam só no provisionamento.
- Um gasto que precisou sair da reserva por falta de provisionamento é sinal para criar a
  linha no mês seguinte e repor a reserva (`construcao-e-uso.md`).

## 8. Erros comuns

- Esquecer as despesas anuais e chamar de "emergência" o IPVA de janeiro [A:fztNSU1GNWs]
  [C:2.6].
- Pagar Natal, viagem ou promoção com a reserva [C:Hangout 04].
- Pensar só no preço de compra de um sonho e esquecer a manutenção anual (IPVA, seguro,
  condomínio, conservação) [C:2.4].
- Provisionar em produto que oscila ou que vence depois da data.
- Guardar o provisionamento junto com a reserva e não saber quanto é de cada um.
