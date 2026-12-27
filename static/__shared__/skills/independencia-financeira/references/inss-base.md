# INSS como base: piso incerto, não plano

Convenção: regras previdenciárias públicas mudam por reforma. Os números das fontes sobre idade
e tempo de contribuição **não constam da base verificada** em 2026-12-27; confira no Meu INSS
(gov.br/inss) e via `regras-financeiras-vigentes-br` antes de usar. Fontes [S:id] Sardinha,
[A:id] AUVP, [C:aula] curso.

## Princípio

O regime é de **repartição**: os ativos pagam os aposentados atuais, sem conta individual. A
razão entre ativos e aposentados está caindo, e o benefício usa a média de toda a vida
contributiva, não o último salário [A:DlmogLszE3A][S:l2ceA9ufqrg][A:VCTfEIErO4g]. O curso vai
na mesma linha: não planeje com as regras atuais, suponha novas reformas e idade maior
[C:1.2][C:Hangout 05][C:Hangout 06] — e acertou ao prever a reforma que veio com a EC 103/2019.

## Como usar o INSS no plano

1. **Levante o histórico.** Anos de contribuição de cada cônjuge, média salarial, se é servidor
   e se entrou antes ou depois da Funpresp [A:DlmogLszE3A].
2. **Estime o benefício de forma conservadora** (simulação no Meu INSS, com desconto pela
   incerteza de reforma). Não use o último salário.
3. **Abata do gasto só a partir da idade de início.** Numa IF precoce, os anos até o benefício
   são uma ponte paga pelo patrimônio (ver `numero-de-if.md`, ajuste INSS). No script, a flag
   `--renda-passiva-mensal` supõe a renda desde o primeiro dia da IF.
4. **Valorize a parte de seguro.** A contribuição compra cobertura de invalidez, pensão e
   longevidade que uma carteira própria não replica sem custo. Proteção familiar:
   `protecao-familiar-seguros`.
5. **Mantenha a contribuição se pretende usar PGBL:** a dedução de até 12% exige contribuir ao
   RGPS ou RPPS (aposentados por esses regimes estão dispensados; verificado em 2026-12-27 —
   reverificar via regras-financeiras-vigentes-br). Ver `previdencia-privada-pgbl-vgbl.md`.

## Números das fontes (não verificados na base)

| Valor | Fonte | Status |
|---|---|---|
| 65 anos (homem) / 62 (mulher); 20/15 anos de contribuição mínima; 40 anos para benefício integral, pós-EC 103/2019 | [A:DlmogLszE3A] | Não consta da base verificada. Os 20 anos para homens valem para quem se filiou depois da reforma; há regras de transição |
| Servidor pós-Funpresp: benefício limitado ao teto do INSS | [A:DlmogLszE3A] | Regra estrutural; valor do teto não verificado na base |

## Regras de decisão

- Se é servidor que entrou depois da Funpresp, planeje a complementar: o benefício fica limitado
  ao teto do INSS [A:DlmogLszE3A].
- Se recebe aposentadoria por invalidez (por incapacidade permanente, após a EC 103), não
  arrisque o benefício buscando renda extra [C:Hangout 05]. A regra confirmada na base: quem
  **retorna voluntariamente à atividade tem a aposentadoria cancelada automaticamente** a partir
  do retorno (Lei 8.213, art. 46); na recuperação da capacidade, cessação imediata ou redução
  gradual em até 18 meses (art. 47) (verificado em 2026-12-27 — reverificar via
  regras-financeiras-vigentes-br). Caso concreto: advogado previdenciário.
- Se é autônomo, PJ ou MEI e não recolhe INSS, perde a dedução do PGBL e as coberturas de
  seguro do regime; avalie com contador o recolhimento (ver `aumento-de-renda`).
- Se o plano depende de "o INSS vai quebrar", troque a premissa: o risco realista é benefício
  menor e regras mais duras, não calote nominal.

## Erros comuns

- Contar com o último salário no INSS [A:DlmogLszE3A].
- Ignorar o INSS por completo e com isso subestimar a renda do casal na velhice (ou, ao
  contrário, contar com as regras atuais).
- Planejar sobre um único imóvel + INSS nas regras de hoje: os riscos se somam [C:Hangout 06].
- Abater o INSS desde o primeiro dia de uma IF aos 45.

## Posições e contraponto

- "O INSS vai quebrar com certeza; é uma pirâmide legalizada" [S:l2ceA9ufqrg][A:DlmogLszE3A];
  "INSS é pirâmide; previdência própria em ações é mais rentável" [A:YgnLdehDgQM]. Contraponto:
  repartição tem respaldo constitucional e do Tesouro; a contribuição é obrigatória para o
  formal e inclui componentes de seguro. A AUVP também traz a crítica ao modelo chileno de
  capitalização [A:DlmogLszE3A]. Posição mais robusta: a da AUVP — conte o INSS como piso e
  cobertura, com desconto.
