# Verificação de registro: CVM, BCB, B3, CNPJ e profissional

Roteiro para confirmar que quem oferece está autorizado a oferecer, e que o dinheiro vai para
uma conta em nome do investidor. Endereços de consulta mudam de lugar nos sites oficiais;
quando um caminho abaixo não abrir, procure pela função descrita no site do órgão.

## Sumário

- Quem regula o quê
- Passo a passo da checagem
- O que cada resultado significa
- FGC e FGCoop: o que é e o que não é coberto
- Profissional: assessor, consultor, analista, gestor
- Erros comuns

## Quem regula o quê

| Oferta | Regulador / registro a conferir |
|---|---|
| Banco, financeira, instituição de pagamento, conta digital, CDB, LCI, LCA | Banco Central (instituição autorizada) e FGC para a cobertura |
| Cooperativa de crédito | Banco Central; garantia pelo FGCoop, não pelo FGC [S:1i92Sn4fCg0] |
| Fundo de investimento, oferta de valor mobiliário, CRI, CRA, debênture, crowdfunding, contrato de investimento coletivo | CVM (registro do fundo/oferta e do ofertante) [A:BF8Ubzf_6vQ] |
| Corretora, distribuidora, custódia | CVM e B3; selos de qualificação da B3 como reforço [C:9.2] [C:9.2-corretoras] |
| Assessor de investimento, consultor, analista, gestor | CVM (habilitação/credenciamento) [C:Hangout 05] [C:9.1] |
| Previdência, seguro, título de capitalização | Susep (não detalhado nesta base) |
| Consórcio | Banco Central (administradora autorizada; não detalhado nesta base) |

Regra que atravessa tudo: o risco de crédito está no **emissor** do título, não na corretora.
Os ativos custodiados na B3 continuam do investidor se a corretora quebrar; o que fica exposto
é o saldo em caixa não aplicado [C:9.2] [C:9.2-corretoras] [C:Hangout 03].

## Passo a passo

1. **Nome exato e CNPJ** de quem recebe o dinheiro. Se quem recebe não é quem oferece (o
   "parceiro", a "plataforma", a conta de pessoa física), pare: o item 3 do checklist já
   reprovou [S:w1TjWFl5hns] [A:IOWwvZ06P_A].
2. **CNPJ na Receita:** data de abertura, capital social, atividade (CNAE) compatível com o que
   vende, sócios. Capital de R$ 1 mil e 9 meses de vida foram os sinais de um golpe relatado
   [S:w1TjWFl5hns] [S:2R0G4t-20ig].
3. **CVM:** consulte o nome da empresa e do profissional no cadastro de participantes e nos
   alertas publicados sobre atuação irregular. Se houver suspensão ou alerta, não entre; se já
   entrou, saia o quanto antes [C:Hangout 05] [C:Hangout 09]. Para fundo: pegue o CNPJ e abra
   regulamento e lâmina na CVM [C:Hangout 13].
4. **Banco Central:** confira se a instituição que capta (banco, financeira, instituição de
   pagamento, cooperativa) consta como autorizada e a qual conglomerado pertence. O conglomerado
   importa para o limite do FGC (o Will Bank pertencia ao grupo Master).
5. **B3 / extrato da custódia:** depois de aplicar, o ativo deve aparecer no seu CPF na área do
   investidor da B3 (para títulos registrados lá) ou no extrato da instituição. Nada aparece em
   seu nome = não há ativo seu.
6. **Processos e reclamações:** busca do CNPJ e dos sócios em tribunais e em sites de
   reclamação. Reclamação de "não consigo sacar" é o sinal mais forte de esquema em colapso.
7. **Conta de destino:** o dinheiro vai para conta da própria instituição em seu nome (TED/Pix
   para conta de titularidade sua na corretora, ou débito na conta do banco emissor)? Pix para
   CPF de terceiro, "conta de liquidação" de pessoa física ou carteira de cripto indicada por
   alguém reprova.

## O que cada resultado significa

- **Registrado e sem alerta:** a empresa existe e é autorizada. **Não** quer dizer que o produto
  é bom nem barato. Segue para a triagem de produto (`renda-fixa-brasil`) e de custo
  (`conflito-de-interesse-coe-e-venda-agressiva.md`).
- **Não encontrado:** se a oferta é de investimento com retorno, falta de registro já é
  irregularidade. Não entre.
- **Alerta ou suspensão da CVM:** atividade irregular declarada. Saia e documente (ver
  `se-ja-caiu.md`).
- **Instituição autorizada, mas produto fora dela** (ex.: "gerente" do banco que oferece
  aplicação por WhatsApp pessoal, com Pix para outra conta): trate como golpe de falsa
  identidade e confirme pelo canal oficial da instituição.

## FGC e FGCoop

Números **verificados em 2026-12-27 — reverificar via regras-financeiras-vigentes-br**:

- Cobertura de **R$ 250 mil por CPF por instituição ou conglomerado**, incluindo principal e
  rendimentos até a data da quebra; teto global de **R$ 1 milhão a cada 4 anos** por credor
  (Regulamento do FGC, Anexo II da Res. CMN 4.222, alterada pela Res. 5.279/2026).
- Cobertos: depósitos à vista, poupança, CDB, RDB, contas-salário, LC, LH, LCI, LCA, LCD e
  compromissadas de empresa ligada. **LIG não é coberta** (correção da base de fatos de
  2026-12-27). Não cobertos: instrumentos subordinados, captações no exterior, CRI, CRA,
  debênture, CCB, fundos, P2P, COE como produto de mercado de capitais.
- **O FGC não usa intermediários e não cobra taxa para pagar a garantia.** Golpes de
  "intermediação do FGC" acompanham toda liquidação: quem cobra para "adiantar" ou "liberar" o
  pagamento é golpista. O pedido é feito no canal do próprio FGC.
- O FGC é entidade privada mantida pelos bancos, não órgão público [S:1i92Sn4fCg0].
- Cooperativa de crédito: FGCoop, não FGC; o cooperado é sócio [S:1i92Sn4fCg0].
- Conta conjunta divide o limite entre titulares; contas individuais do casal dobram a cobertura
  [S:1i92Sn4fCg0].

Dimensionamento de CDB dentro do FGC (valor no vencimento, mapa CPF × conglomerado) é da skill
`renda-fixa-brasil`.

## Profissional

- Pergunte **como a pessoa é remunerada por aquele produto** e se ela pratica o que ensina
  [C:9.1] [C:Bônus 9]. Detalhe em `conflito-de-interesse-coe-e-venda-agressiva.md`.
- Verifique na CVM se a pessoa é habilitada para a função que exerce [C:Hangout 05] [C:9.1].
- Prefira quem explica o porquê de cada indicação e ensina, em vez de criar dependência; busque
  indicações [C:Hangout 05].
- Mesmo contratando, não terceirize 100%: saiba o básico para avaliar o trabalho [C:9.1]
  [A:FcoRKDQuSkU].
- Custo do serviço em % do patrimônio: R$ 600 por ano sobre R$ 10 mil é 6% a.a., inviável;
  serviço contínuo precisa ser barato em %, serviço educativo dilui o custo pelos anos de uso
  [C:Hangout 06].

## Erros comuns

- Achar que registro da empresa aprova o produto.
- Achar que CNPJ ativo é registro de investimento: qualquer um abre CNPJ.
- Achar que banco é mais seguro que corretora, ou confundir corretora com emissor [C:Hangout 03]
  [S:1i92Sn4fCg0].
- Confiar em print de "registro" enviado pelo próprio vendedor em vez de consultar a fonte.
