# Clipagem medida · base comum das fichas X

Leia antes de aplicar qualquer ficha X de [estilos extras](estilos-extras.md). É a base que os guias escritos seguem e o padrão de acabamento que toda peça nova herda. O briefing prevalece; estes são os pisos mínimos, não o teto.

## A voz é o relógio

Produza ou aprove a voz inteira antes de desenhar qualquer imagem. Tudo espera o momento em que é falado.

- Salve os tempos de cada palavra (início e fim), não só o texto. A edição inteira nasce dessa lista.
- Nunca estique nem acelere fala: cada frase toca a 1,0×, amostra por amostra. Fala acelerada parece nervosa e a boca descasa.
- Corte só no silêncio mais quieto da pausa, medido na energia da voz (janelas de 10 ms), nunca no tempo do transcript. Meta: junção e pausa a pelo menos 30–40 dB sob as palavras. Duas palavras que a voz emenda ficam inteiras.
- Pausas alvo de 0,3 a 0,5 s entre pensamentos: nem atulhada, nem morta. Pausa sem falante não recebe loop de room tone — gera zumbido.
- Take gerado curto ou apressado no fim? Peça uma frase extra descartável e corte essa frase na pausa; a linha real nunca sai corrida.
- Leia o resultado de volta com reconhecimento de fala: palavra por palavra, na ordem, sobre o mp4 final.

## A imagem segue a voz

A boca acompanha o áudio, nunca o contrário.

- Na palavra, a imagem do falante roda a 1,0×; só na pausa ela respira mais devagar ou mais rápido. Nunca desacelere um quadro com a boca aberta — boca congelada aberta é falha de entrega.
- Confira sincronia nos fechamentos (b, m, p) e medindo abertura de boca contra energia da voz, take por take, no vídeo final.
- Em clipe gerado, examine as mãos a cada ~6 frames na metade inferior, dentro do corte e no cru que aparecer na tela. Nunca peça contagem nos dedos; mãos descansam.
- Todo still de pessoa: boca fechada, olhos abertos.
- Novas falas na mesma boca: mesma persona, mesma primeira moldura, uma fala nova por slot; cada palavra nova ocupa o vão da palavra antiga com velocidade única entre 0,8× e 1,25×. Remendo de voz esticada sobre vídeo velho descarta a versão.

## Palavras com recorte

- Recorte a pessoa quadro a quadro (matte) e meça a linha do topo da cabeça: a palavra grande entra por baixo dessa linha e o cabelo cobre o resto. Nenhuma palavra toca cara, boca ou olho.
- Legenda entra um quadro antes de ser ouvida; sai depois do tempo de leitura, nunca antes de a pessoa terminar de ler.
- Uma palavra grande por cena, na cor alta; as outras pequenas e calmas. Proibido: texto sobre texto, palavra que some antes de lida.
- Nada aparece do nada: cada elemento tem entrada própria, em menos de meio segundo, escalonada — sai do borrado pro nítido, cresce, desenha-se. Enquanto está parado, deriva devagar.

## Um objeto por linha

- Cada frase ganha uma coisa visível que a encena. Frase sem objeto mostrável é reescrita, não ilustrada com ícone genérico.
- Monte a mesa de objetos: fala / objeto / como entra / o que faz na palavra tônica / como abre a cena seguinte.
- O objeto abre a próxima cena em cerca de 0,6 s: passa na frente da câmera, fecha sobre ela, voa por uma letra. Mais rápido parece defeito, mais devagar parece espera.
- Fundo plano para recorte limpo; se o assunto tiver a cor do fundo, troque a cor do fundo. Luz de estúdio sempre do mesmo lado em toda a série: as imagens parecem um conjunto.

## Som com dono

- Liste tudo que se move na tela; cada coisa visível ganha um som, e o pico do som cai no momento em que a coisa pousa. Sem imagem para apontar, o som sai.
- Uma família de sons por peça, coerente com o tema. Cada som de biblioteca no máximo três vezes; gravação real vence stock.
- Nada em cima de palavra falada: efeitos abaixam enquanto a voz fala, e a voz fica pelo menos 8 dB acima de tudo.
- Música: um leito discreto; o drop cai num corte planejado; o hit final logo depois da última palavra. Mix final em −14 LUFS, pico verdadeiro sob −1 dB.
- Teste duplo: de olhos fechados, entende-se; no mudo, também.

## QA numérico no vídeo final

Todo número abaixo é medido no mp4 final, não nas partes.

- Velocidade de voz 1,0× (sem exceção); junções e pausas com seus dB; pausas em segundos.
- Lábios por take, em ms ou quadros; mãos conferidas; zero quadros que voltam em movimento — curvas unidirecionais, suavizadas, sem tremer.
- Diferença de brilho quadro a quadro: salto duro só em corte ou transição planejada; qualquer outro salto é defeito.
- Sons contados (quantos, quantos repetidos), cada um com imagem; −14 LUFS, pico verdadeiro.

## Processo

- Plano por cena antes do render: para cada trecho, imagem, leiaute, papel claro ou escuro e transição. Mostre um still por cena e espere aprovação antes de renderizar tudo.
- Nota de correção no formato: tempo + o que se vê + o que se quer. Mude só aquilo e salve versão nova.
- Ao copiar um estilo de referência, coloque as duas versões lado a lado e cace onde estão parecidos demais: espelhe leiautes, mude o miúdo, troque os sons, deixe a nova voz ditar o ritmo.
- Roteiro que não tem imagem vira roteiro que tem; leia em voz alta uma vez — tropeçar duas vezes na mesma palavra mata a palavra.
