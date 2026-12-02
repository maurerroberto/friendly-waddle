# Regras do texto das fichas (Roberto, 02/12/2026)

1. O texto não cita a fonte do dado.
2. O preço aparece no máximo 1 vez no texto.

# Regra 1: o texto da ficha não cita a fonte do dado

## O que não pode aparecer
Em nenhum texto publicado (fichas, títulos, metas, páginas de categoria e de bairro):
- "segundo a descrição atual" / "segundo a descrição" / "descrição atual"
- "de acordo com o cadastro" / "conforme o cadastro" / "segundo o cadastro" / "pelo cadastro" / "no cadastro" / "informado no cadastro" / "consta no cadastro"
- "ficha técnica" / "segundo a ficha" / "conforme a ficha"
- "conforme o anúncio" / "segundo o anúncio"
- qualquer variação que diga ao leitor de onde o dado saiu

Permitido: "cadastro de locatário", "cadastre seu imóvel" e outros nomes de processo da imobiliária.

## Como reescrever
| Antes (proibido) | Depois |
|---|---|
| Segundo o cadastro, a casa tem 3 suítes e 250 m² de área construída. | A casa tem 3 suítes e 250 m² de área construída. |
| De acordo com a ficha técnica, o terreno mede 1.200 m². | O terreno mede 1.200 m². |
| Conforme a descrição atual, a sala tem lareira. | A sala tem lareira. |
| A área informada no cadastro é de 300 m². | A área é de 300 m². |

- Escreva o fato direto, com a mesma palavra-chave e o mesmo número que já estavam na frase.
- Se a expressão estava ali porque o dado era incerto (cadastro e descrição antiga não batem), **tire o dado do texto**. Não troque a fonte por "aproximadamente" ou "cerca de" sem base.
- Mantenha o tamanho da frase parecido. Quase sempre a frase fica só mais curta, o que costuma ajudar a legibilidade na Semrush.

# Regra 2: o preço aparece no máximo 1 vez

- Em cada campo de texto (texto da ficha, meta description), o preço aparece **uma vez só**. O título pode ter o preço, se já tiver hoje.
- As outras menções saem ou viram "o valor", "o preço pedido", "o investimento", sem repetir o número.
- Vale qualquer forma de escrever o preço: "R$ 1.250.000", "R$ 1,25 milhão", "1,25 milhão de reais", "850 mil reais".
- O script marca a ficha com "PREÇO REPETIDO (Nx)" e lista as menções encontradas.

| Antes | Depois |
|---|---|
| Casa por R$ 1.250.000 no Capivari. (...) O valor de R$ 1,25 milhão inclui os móveis. | Casa por R$ 1.250.000 no Capivari. (...) O valor inclui os móveis. |

## Passo a passo no computador do Roberto (Claude local)
1. Rodar, num comando só:
   `py -3 -X utf8 "D:\Claude roberto@imoveisem\ferramentas\achar_frases_proibidas.py" "D:\Claude roberto@imoveisem\textos" "D:\Claude roberto@imoveisem\frases-proibidas.csv"`
   (copie o script deste repositório para essa pasta antes). O CSV lista ficha, campo, expressão e a frase inteira.
2. Para cada ficha do CSV, em ordem de visitas:
   1. Conferir no painel do Kenlo se o texto publicado é igual ao local (o painel é a verdade; regra 9.4 do HANDOFF).
   2. Reescrever só as frases do CSV, pelas tabelas acima (fonte do dado e preço repetido) (`trocar_local.py`), sem mexer no resto.
   3. Medir o documento inteiro de novo na Semrush SWA (documento novo, texto colado inteiro).
   4. **Gravar só se a nota for igual ou maior que a nota publicada** (e no mínimo 9,0). Se cair, ajustar 1 a 2 vezes pelo painel da Semrush; se ainda cair, gravar a versão sem a expressão só se a queda for de no máximo 0,1 e avisar o Roberto na lista. A regra do Roberto (tirar a expressão) vale mais que 0,1 de nota.
   5. Travas de sempre: hash igual ao medido, proteção das características (área, quartos, suítes, banheiros, vagas) antes e depois, só resposta Dialog, conferir por recarga, registrar na central.
3. Rodar o script de novo no fim: o CSV tem que sair vazio.
4. Títulos e metas também entram: o script olha todos os campos de texto do JSON.
