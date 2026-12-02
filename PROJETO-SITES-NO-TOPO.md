# Projeto Sites no Topo: ponto de retomada

Pasta do projeto no computador: `D:\Claude roberto@imoveisem`. Atualizado em 01/10/2026. Objetivo: todas as fichas do .com no Kenlo com nota de SEO o mais perto possível de 98% na Semrush (alvo de 9,7 ou mais no SEO Writing Assistant, com tudo verde).

## Onde paramos

- **Atualização do Roberto (01/10/2026): 221 fichas feitas até o momento.** Os números abaixo (131 fichas, posições 1 a 36) são de antes dessa atualização e ficaram desatualizados. A central tem a lista exata.
- **Total de imóveis ativos no Kenlo/Vista (01/10/2026): 790** (imob.valuegaia.com.br, busca de imóveis da agência com status ativo). Com 221 feitas, faltam cerca de 569, se todas as 221 estiverem entre os ativos. Confirmar cruzando a lista da central com os 790 ativos: fichas feitas que hoje estão inativas não contam, e fichas ativas sem texto novo entram na fila.
- **As 100 mais visitadas precisam ser verificadas**, porque o Roberto não confirmou se terminaram todas. Abrir cada uma no Kenlo e conferir se o texto novo está gravado e íntegro.
- Antes da atualização: cerca de 131 fichas do .com estavam no Kenlo com o texto novo, gravadas e conferidas.
- 100 fichas mais visitadas: as posições 1 a 36 estão prontas. As posições 37 a 99 pararam no meio, porque os agentes bateram no limite semanal de uso, que libera em 03/10 às 11h.
- Antes de retomar as posições 37 a 99, confira o que já foi gravado. Isso vale principalmente para as fichas que estavam sendo salvas na hora da parada, e também por causa do alerta do teclado: numa aba em segundo plano, letras podem ter sido digitadas na aba de outro redator.
- A CA0312 (mansão) ficou fora porque já tem 9,8.
- O agente que ia ampliar o guia de bairros parou antes de começar.
- A lista detalhada do que falta, as palavras-chave por ficha e a receita dos textos estão na "central", no computador do Roberto.

## O que funcionou (técnica)

- Palavra-chave bem específica, por exemplo "terreno à venda na Vila Capivari com 2.060 m²".
- O texto usa só dados reais do cadastro. Quando o cadastro e a descrição antiga não batem, o texto não cita o número.
- **REGRA DO ROBERTO (02/12/2026): o texto nunca cita a fonte do dado.** Proibido escrever "segundo a descrição atual", "segundo a descrição", "de acordo com o cadastro", "conforme o cadastro", "pelo cadastro", "informado no cadastro", "ficha técnica", "segundo a ficha", "conforme o anúncio" e variações. O fato vai escrito direto: em vez de "Segundo o cadastro, a casa tem 3 suítes", escreva "A casa tem 3 suítes". Se o dado é incerto (cadastro e descrição não batem), ele sai do texto: não se usa a fonte para se proteger. "Cadastro de locatário" ou "cadastre seu imóvel" (processo da imobiliária) é permitido. Para achar as ocorrências: `ferramentas/achar_frases_proibidas.py`. Instruções em `ferramentas/REGRA-SEM-CITAR-FONTE.md`.
- **REGRA DO ROBERTO (02/12/2026): o preço aparece no máximo 1 vez no texto da ficha.** Vale para cada campo: uma vez no texto, e no título só se já fizer parte dele. Nas outras menções, troque por "o valor", "o preço pedido" ou tire a frase. O mesmo script aponta "PREÇO REPETIDO".
- O texto cabe no limite do Kenlo, de cerca de 800 palavras.
- Depois de gravar, recarregar a ficha no Kenlo para conferir.
- Não usar o teclado automático em abas em segundo plano.
- **Regra para terrenos (e casas com terreno aproveitável):** ler a lei de zoneamento (uso e ocupação do solo) de Campos do Jordão e incluir na ficha o que pode ser feito no terreno, de acordo com a zona do bairro:
  - recuos (frente, fundos e laterais);
  - aproveitamento do terreno (coeficiente de aproveitamento e taxa de ocupação);
  - até quantos m² pode construir;
  - número de edificações permitidas;
  - quantos andares (gabarito/altura);
  - tipo de comércio ou residência permitido no local.
  Quase todos os terrenos da cidade podem ter até 3 edificações (regra do Roberto). Destacar isso como ideal para quem quer construir moradias ou chalés para alugar por Booking ou Airbnb. Só citar o que estiver confirmado na lei para a zona daquele terreno. Base: ZONEAMENTO.md (mesma pasta).
  - **Confirmado pelo Roberto (06/10/2026):** são 3 construções no terreno, nos terrenos em que a zona permite. Escrever "o terreno permite até 3 construções" só quando a lei permitir para aquela zona e tamanho de lote. A pesquisa de 01/10 tinha levantado a dúvida "casa principal, de hóspedes e de caseiro", e ela está resolvida por essa confirmação.
  - **Antes de usar números,** abra o PDF da Lei 4.144/2022 e preencha as Tabelas 07 e 08 no ZONEAMENTO.md (recuos, taxa de ocupação, coeficiente, lote mínimo, permeabilidade e área mínima por unidade): https://aeacj.com.br/wp-content/uploads/sites/5/2024/03/Lei-ordinaria-4144-2022-Campos-do-jordao-SP.pdf . A pesquisa na nuvem não conseguiu abrir a lei. Verifique também o PL 43/2026, que altera a 4.144.
  - **Zona de cada bairro:** não confirmada. Use o mapa de zoneamento oficial ou consulte a Prefeitura.
  - **Já confirmado:** no máximo 2 pavimentos em qualquer zona. Exceções: ZR2 pode ter 3 pavimentos com terreno acima de 5.000 m² e ocupação de até 15%; ZR3, com terreno acima de 7.500 m² e ocupação de até 15%. O município inteiro é área de proteção ambiental.

## Fichas fora da fila

- **SI0009**: a Semrush pede mais de 980 palavras e o Kenlo comporta cerca de 800.
- **CA0503**: a nota ficou em 7,5. Falta a área e o número de banheiros, e existe outra "Vila Albertina" em Ribeirão Preto.
- **AP0218**: está cancelada no Kenlo e não aparece no site.

## Guia de bairros: ampliação pronta (01/10/2026)

Os 20 bairros novos estão em `GUIA-BAIRROS.md` (um arquivo por bairro em `guia-bairros/`). Lotes: os 5 citados, os 6 sem seção e 9 extras (Vila Everest, Umuarama, Vila Santo Antônio, Jardim Califórnia, Vila Sodipe, Recanto Feliz, Vila Britânia, Vila Natal e Vila Floresta). Ainda faltam distâncias de carro por rota e altitude, porque a rede da sessão na nuvem bloqueou o OpenStreetMap. As fichas desses bairros podem ser completadas usando só o que tem fonte.

### Pedido original

Para cada bairro: perfil, pontos importantes, distância até o Capivari e fontes. São cerca de 20 bairros para começar: Atalaia, Vila Paulista, Vale Feliz, Floresta Negra, Alpes de Campos do Jordão e outros.

Ainda não têm seção no guia: Quebradas, Vila Nadir, Parque Imbiry, Nova Capivari, Jardim Belvedere e Vila Iara. As fichas desses bairros precisam ser completadas depois.

## Perguntas pendentes para o Roberto

- AP0179: o edifício é o Petit Palais?
- AP0121: posso marcar o Saint Gallen no campo do edifício?
- AR0013: o potencial de 44 apartamentos está confirmado?
- CA0489: o terreno tem 3.849 m² ou 3.810 m²?
- CA0436: também está para alugar por R$ 25.000?
- CA0219: são 6 ou 5 dormitórios?
- CA0348: são 4 ou 3 suítes?
- AP0218: continua cancelada?
- CA0503: quais são a área e o número de banheiros?
- O nome certo é "Villaggio Baronesa" (como na CA0372) ou "Villagio Baronesa" (como na TE0049)?
- CA0514 e TE0154: o bairro certo é o do endereço ou o que aparece no site?
- CA0306: a casa tem lareira?

## Perfil da Empresa no Google (suspenso)

- **CEP: decidido pelo Roberto em 03/11/2026 → 12467-012** (opção b). Endereço oficial: Av. Frei Orestes Girardi, 1423, Loja A, Vila Abernéssia, Campos do Jordão - SP, 12467-012. Na contestação, anexar comprovante de endereço com esse CEP, porque o cartão do CNPJ mostra 12460-000. Usar o mesmo CEP em todos os diretórios e no pedido à Kenlo.
- **Contestação enviada pelo Roberto em 03/11/2026** pelo Suporte do Perfil da Empresa, com o CEP 12467-012, o cartão do CNPJ, o comprovante de endereço e a foto da fachada. Número do caso: (a informar). Não criar perfil novo nem enviar outra contestação enquanto o caso estiver em análise.
- **Ferramenta de contestação**: está travada com o aviso de "conta restrita". O caminho é o Suporte do Gerenciador, por chat ou e-mail, com a mensagem já redigida, o cartão do CNPJ e a foto da fachada. Falta o ok do Roberto para enviar.

## Lembrete

Decisão do Roberto (29/10/2026) sobre as ferramentas:
- **Semrush:** manter. É o plano Guru mensal, de US$ 309,95, no cartão final 0759. A última cobrança foi em 30/09, então a próxima deve cair em 30/10.
- **DataForSEO:** manter. É saldo pré-pago, sem mensalidade (compra de R$ 274,00 em 26/09).
- **Ahrefs:** cancelada pelo Roberto em 29/10/2026. Até o fim do dia não tinha chegado no Gmail nem recibo da renovação nem e-mail de confirmação do cancelamento. O plano é o Standard, de US$ 249 por mês, e renovaria em 29/10. Daqui em diante, usar o Ahrefs Webmaster Tools gratuito.

## Como retomar (texto para colar no Claude do computador)

Retome o Projeto Sites no Topo de onde parou, sem retrabalho.
1. Leia a central, este arquivo e o GUIA-BAIRROS.md (mesma pasta).
2. Antes de escrever qualquer ficha, monte a lista do que já está pronto: as 221 fichas já feitas (confira a lista exata na central). Para as posições 37 a 99, abra cada ficha no Kenlo e confira se o texto novo já está gravado e íntegro (atenção ao problema do teclado). Só reescreva as que não estiverem prontas ou estiverem corrompidas.
3. Continue pelas que faltam, com a mesma receita: palavra-chave específica, só dados reais do cadastro, até cerca de 800 palavras, nota 9,7 ou mais e tudo verde no Assistente de Redação SEO da Semrush, e recarregar a ficha no Kenlo para conferir. Não usar o teclado automático em abas em segundo plano.
4. Para o trecho do bairro, use o GUIA-BAIRROS.md. Nos terrenos, aplique a regra de zoneamento (seção "O que funcionou") usando o ZONEAMENTO.md. Não use nada que esteja em "Pontos não confirmados".
5. Deixe de fora SI0009, CA0503 e AP0218 até o Roberto responder as perguntas pendentes.
6. Depois das 100 mais visitadas, siga para as demais fichas do .com e continue sem parar até finalizar todas.
