# Benchmark e avaliação de desempenho

Como saber se a carteira vai bem: régua certa por classe, janela mínima, ponderação pelo tempo
e retorno líquido real.

## Procedimento

[S:by0skE9uM-c] [S:GSkkaOEeZ3g] [A:IdTttKoVQj0] [A:wTLgvDi-ObA] [C:Hangout 03] [C:Hangout 07] [C:9.6]

1. **Esperar pelo menos 1 ano** e conferir o preço médio, consolidando todas as corretoras.
2. **Comparar cada classe com seu benchmark**, nunca a carteira inteira com um índice só:

   | Classe | Benchmark |
   |---|---|
   | RF pós | CDI |
   | IPCA+ | IPCA (+ taxa contratada) |
   | Ações BR | Ibovespa |
   | FIIs | IFIX |
   | Ações EUA | S&P 500 (em reais, para quem gasta em reais) |

3. **Rentabilidade ponderada pelo tempo:** cada aporte só conta a partir do período em que entrou; sem isso, aportes grandes recentes distorcem o resultado.
4. **Alvo: andar perto do benchmark.** Descolar muito (para cima ou para baixo) indica risco acima da média. Carteira defensiva não bate o CDI em 2-3 meses, e isso não é motivo para abandoná-la.
5. **Abaixo do benchmark:** primeiro descubra a causa (custo, ativo ruim, classe num ciclo ruim). Desempenho fraco não é motivo para mudar a alocação-alvo, que só muda pelas duas razões do documento de estratégia [C:9.6]. Na seleção de ações, pare de aportar em empresas sem lucro e direcione o aporte pela regra de balanceamento. O Sardinha sugere subir a RF para 40-50% [S:GSkkaOEeZ3g], uma posição opinativa que conflita com a regra escrita.
6. **Rentabilidade líquida real da carteira inteira (curso):** nominal menos IR, todas as taxas e inflação, calculado **por divisão**: (1 + nominal líquido) ÷ (1 + inflação) − 1. Subtrair é só aproximação.
7. **Julgar pela queda, não só pelo retorno:** a carteira cumpre o papel se a maior queda real ficou dentro da tolerância declarada no início.

## Régua de retorno real líquido do curso

< 3% a.a. ruim; 3-6% satisfatório; > 6% excelente (exige RV, segundo o curso; a maioria fica
em 3-4%) [C:Hangout 03]. O curso cita 6-8% a.a. real como expectativa [C:Hangout 10]. Para planejar décadas, use 4-6% real líquido, porque custos, IR e anos ruins puxam a média para baixo (dono: independencia-financeira).

**Leitura de especialista:** a régua absoluta envelhece com o ciclo. Com Selic de 13,75%, CDI
de 13,65% e IPCA 12 meses de 4,82% (verificado em 2026-12-27 — reverificar via
regras-financeiras-vigentes-br), o juro real bruto do pós é (1,1375 ÷ 1,0482) − 1 ≈ 8,5% e o
CDI líquido de 15% de IR rende ≈ 6,5% real — a régua de "excelente" é alcançada sem risco.
Compare com o **CDI líquido do mesmo período**, como o curso faz no backtest. O benchmark por
classe é o melhor para diagnosticar; o líquido real é a melhor medida de resultado para a família.

## Ibovespa como benchmark

O Sardinha passou a chamar o Ibovespa de "índice de trader" e preferir índices por qualidade,
incluindo o da própria casa [S:ZkXD6oVjRK4] [S:Q6c6wq3gq5g] [S:D1G6R12CUXQ]; o curso usa o
índice próprio no backtest [C:9.6]. Contraponto: o Ibovespa segue como padrão de mercado e
referência de custo de oportunidade passivo; abandoná-lo facilita a autoilusão sobre o próprio
desempenho, e ambas as recomendações têm conflito de interesse.

## Gap de comportamento

- Investidor médio ~3% a.a. abaixo do S&P 500 (Dalbar, 1992-2012) [S:imCBo_Vkvac].
- Fundo americano campeão de 2000-2009: +18,2% a.a.; cotista médio do mesmo fundo: −11% a.a., porque entrava depois das altas e saía depois das quedas [C:Webinário].
- 97% dos day traders com prejuízo; 66% dos fundos ativos perdem para o índice [S:s0EZU0lyUzQ].

Medir desempenho com frequência alta alimenta exatamente esse gap: revise por calendário, não
pela cotação do dia.

## Erros comuns

| Erro | Correção |
|---|---|
| Comparar a carteira inteira com um índice; julgar em 3 meses | Benchmark por classe; ao menos 1 ano |
| Olhar só a rentabilidade nominal | Líquida real (IR, taxas, inflação) |
| Subtrair a inflação | Dividir os fatores |
| Descontar a taxa de administração de uma cota de fundo que já é líquida | A cota divulgada já desconta a taxa [C:Hangout 13] |
| Ignorar a ponderação dos aportes | Rentabilidade ponderada pelo tempo |
