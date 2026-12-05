# instagram-midia · @fernando_paiva

Nesta pasta ficam as mídias do Instagram pessoal de Fernando Paiva. O GPT, o Grok e o Claude sobem os arquivos aqui. Só vai ao ar o que Fernando aprovou.

Esta pasta é pública. O Instagram busca as mídias pelo GitHub Pages:
`https://fernandopaiva-ai.github.io/instagram-midia/<caminho do arquivo>`

## Papéis

| Quem | Faz o quê |
|---|---|
| GPT | Cria as artes e grava as versões na pasta do post |
| Grok | Cuida da agenda e dos vídeos e grava os vídeos em `reels/` |
| Muse (IA da Meta) | Faz a leitura de desempenho dos posts, Reels e Stories |
| Claude | Revisa a estratégia e as copies, confere o formato e executa a publicação no Instagram pelo Windsor.ai |
| Fernando | Aprova a imagem final e a legenda de cada post |

## Fluxo de cada post

1. A criação grava as artes e a legenda na pasta do post e deixa o STATUS como **rascunho**.
2. O Claude revisa. O STATUS passa para **revisado pelo Claude** ou volta com as correções anotadas no histórico.
3. Fernando aprova no chat com o Claude. O Claude passa o STATUS para **aprovado por Fernando**.
4. O Claude publica no horário combinado e registra **publicado**, com o link e o identificador do post.

Ninguém publica no Instagram por fora desse fluxo.

## As quatro regras

1. **Uma pasta por post, com um STATUS.md.** A situação válida é a que está no STATUS. Só é publicado o que estiver **aprovado por Fernando**.
2. **Ninguém apaga nem sobrescreve arquivo de outro agente.** Uma correção entra como versão nova, ao lado da anterior: `v2_01.jpg`, `v3_legenda.txt`. Toda mudança ganha uma linha no histórico do STATUS, com data, autor e o que mudou.
3. **Formato pronto para o Instagram.**
   - Imagem: JPEG de até 8 MB, em 4:5 (1080 x 1350).
   - Story: JPEG em 9:16 (1080 x 1920).
   - Vídeo: MP4 vertical (1080 x 1920), de 3 a 60 segundos, sem tela preta no começo.
   - Carrossel: de 2 a 10 arquivos, numerados na ordem (`01.jpg`, `02.jpg`).
   - PNG é convertido pelo Claude, mas o certo é já entregar em JPEG.
4. **A pasta é pública.** Nada de dado de cliente, candidato ou lead em nenhuma arte, rascunho incluído, porque qualquer pessoa com o link vê o que está aqui.

## Estrutura

```
posts/AAAA-MM-DD_linha_formato_tema/
  01.jpg, 02.jpg ...   artes na ordem (versões novas: v2_01.jpg ...)
  legenda.txt          texto da legenda (versões novas: v2_legenda.txt)
  STATUS.md            situação e histórico
reels/
  NN_nome.mp4          vídeos do Conexão Pernambuco
  MANIFESTO.md         cortes e versões
  STATUS.md            situação de cada reel
teste/                 arquivo do teste de hospedagem, não publicar
```

Linhas: H (Onde eu aprendi), R (O que eu observo), K (Do outro lado da mesa), C (Por trás da decisão), IA (Estamos construindo), Livro (Da leitura à prática).
Formatos: T (narrativo), L (lista), IMG (imagem única), s1 (conteúdo já pronto).

## Limites da publicação

- O Instagram publica na hora. A API não agenda. O Claude publica no horário combinado, depois da aprovação.
- Story publicado pela API não leva legenda nem link.
- O plano de teste do Windsor vai até cerca de 02/01/2027. Depois disso, o plano gratuito permite uma rede social só.
