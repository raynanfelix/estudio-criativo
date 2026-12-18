# Gramática visual · direção de motion graphics com retenção

Leia antes de decupar qualquer edição com gráficos. Este guia ensina a pensar como diretor de motion design: as decisões vêm da fala e do objetivo, não de um template. Os cinco arquétipos são combinações comprovadas — misture-os com motivo, nunca montagem engessada. Todo acabamento continua seguindo [clipagem medida](clipagem-medida.md) e [montagem por fala](fala.md).

## A regra dos 2,5 segundos

Nenhuma cena fica estática por mais de 2,5 s. Se a fala sustenta um mesmo quadro por mais que isso, algo entra: mudança de plano, punch card, b-roll, filtro ou texto cinético. Planeje a decupagem contando janelas de 1,5–2,5 s no mapa de batidas.

**Beats de respiração:** antes de frases de alto impacto, insira um beat de 0,3–0,5 s (tela preta pura, flash ou whip) — o silêncio visual é o que dá peso à frase seguinte. Um beat a cada mudança de ideia grande, nunca a cada frase.

Alterne entre: *Talking Head (A-roll)* · *Punch Card Tipográfico* · *B-roll Texturizado* · *UI/Card em Grid* · *Beat de Silêncio*. Dois tipos iguais em sequência só se houver motivo declarado no plano.

## Composição em 3 planos (profundidade)

1. **Fundo** — nunca liso: grid fino com marcas `+` nas interseções; papel off-white com sombra diagonal de janela (*gobo shadow*); gradiente escuro radial; faixa curva ou linha Bézier fina; régua milimetrada lateral ou círculo graduado tipo bússola.
2. **Meio** — o elemento que prova a fala: card flutuante com sombra projetada; mockup de celular com caixas de seleção tracejadas e cursor animado; recorte (*sticker*) com *outer glow*; objeto ou retrato em duotone dentro de moldura.
3. **Frente** — paralaxe nos cantos com *motion blur* leve (estrelas de 4 pontas, folhas, notas, formas 3D) + textura global por cima de tudo: *CRT scanlines*, *halftone* ou *film grain*.

## Contraste tipográfico obrigatório

Toda peça cinética combina **duas vozes tipográficas**: uma linha de apoio fina/itálica (a voz que explica) e uma palavra principal gigante em Sans-Serif Bold ou script manuscrita (a voz que grita). Destaque com cor alta + *outer glow*: amarelo-ouro, verde neon ou vermelho vibrante. Palavra secundária nunca compete com a principal: menor, neutra, sem brilho.

## Sincronia de sound design

Cada entrada visual dispara um SFX exatamente no frame de entrada — card pousando, texto aparecendo, transição cortando. Biblioteca da skill (uso máximo 3 por som):

| Evento | Arquivo em `assets/sfx` | Ganho sob a voz |
|---|---|---|
| whoosh (whip, entrada de card) | `ar.wav` / `virada.wav` | ~0,30 |
| pop (texto, sticker) | `toque.wav` / `clique.wav` | ~0,28 |
| hit (punch card, virada de argumento) | `estalo.wav` / `grave.wav` | ~0,35 |
| riser / resolução | `brilho.wav` / `sino.wav` | ~0,30 |

Efeitos abaixam enquanto a voz fala; retorno à câmera nunca recebe efeito.

## Os 5 arquétipos visuais combináveis

### 1. Minimalist Punch-Card
Desfoque gaussiano progressivo no rosto do falante enquanto a palavra gigante assume o centro; beat de tela preta pura; cortes para gradiente escuro radial (`#141414` → `#050505`) com tipografia brilhante centralizada; troca de ângulo de câmera no final do bloco. Uso: a ideia forte que fecha um argumento.

### 2. Documentary Retention (CRT & Halftone)
B-rolls unificados com filtro de scanlines CRT + aberração cromática RGB + grain; stickers recortados com outer glow verde surgindo na mão ou ao lado do falante; mapas com textura halftone e pino 3D; transições de film burn / light leak colorido. Uso: prova, arquivo, contexto factual.

### 3. Editorial Dark/Light Collage
Alternância brusca entre fundo preto texturizado e off-white com sombra de janela; mockups de iPhone com zoom em áreas marcadas por caixas tracejadas e cursor/mão clicando; números de lista metálicos (`#1`, `#2`…) e recortes em duotone vermelho com moldura. Uso: listas, comparações, demonstração de app.

### 4. Hybrid Creator Grid
Talking head escuro com números em vermelho vibrante + script branco, cortando para fundo cinza claro (`#E5E5E5`) com sombra diagonal de janela, faixa curva cinza e quadrado central em grade `+` exibindo ícones 3D ou ilustrações. Uso: o criador explica e a grade mostra o conjunto.

### 5. Pure Kinetic Infographic
Fundo caderno off-white com badge em pílula + esfera 3D; recorte girando dentro de círculo tracejado com contador numérico animado (odômetro); gráfico de barras com seta em zigue-zague; palavras empilhadas dentro de caixas de seleção estilo Figma (8 alças nos cantos); alvo 3D com dardo. Uso: número, processo, passo a passo.

## O plano declarativo (`timeline_plan.json`)

A decupagem vira um JSON que o renderizador executa. Cada bloco define janela, arquétipo, camadas, filtro, transição e som:

```json
{
  "tamanho": [720, 1280],
  "fps": 30,
  "fonte": "fonte.mp4",
  "blocos": [
    {"start": 0.0, "end": 2.4, "archetype": "talking_head",
     "fonte": {"inicio": 0.0},
     "layers": {"texto": {"legenda": true}},
     "post_fx": null, "transition_in": "corte", "sfx": null},
    {"start": 2.4, "end": 4.8, "archetype": "punch_card",
     "layers": {"fundo": {"tipo": "radial"},
                "texto": {"linha_fina": "o jeito caro", "palavra": "ERRADO", "cor_palavra": "#FFD200", "glow": "#FFD200"}},
     "post_fx": {"tipo": "grain", "ganho": 12},
     "transition_in": "preto", "sfx": "hit"}
  ]
}
```

Camadas possíveis em `layers`: `fundo` (tipos `grid`, `gobo`, `radial`, `faixa_curva`, `regra`, `bussola`, `linhas`), `texto` (cinético ou `legenda: true` para a legenda corrente), `cartao` (imagem/card/mockup com sombra, inclinação e flutuação), `ui_callout` (caixa tracejada + cursor sobre `alvo`), `parallax` (lista de elementos nos cantos). `transition_in`: `corte`, `whip_esq`, `whip_dir`, `zoom`, `flash`, `preto`, `leak`. `post_fx`: `crt`, `halftone`, `duotone`, `grain` ou `null`.

## Fluxo de execução (resumo do contrato do SKILL.md)

1. **Decupagem criativa** — mapa de batidas da fala + escolha de arquétipos por janela de 1,5–2,5 s.
2. **`timeline_plan.json`** — todo bloco declara layers, post_fx, transition_in e sfx. Nenhum trecho de fala pode ficar sob um quadro estático além de 2,5 s sem justificativa no plano.
3. **Render e auditoria** — `python scripts/primitives.py plano.json saida.mp4`, depois prancha (`scripts/prancha.py`) e auditoria (`scripts/inspecionar.py`) antes de entregar o MP4.

## Auditoria visual obrigatória

Antes de entregar: prancha com início/pico/fim de cada bloco (olho nu confirma camadas, glow e legibilidade) + `inspecionar.py` (contagem de quadros, LUFS, eventos de preto e silêncio). Eventos de preto listados devem ser exatamente os beats planejados — preto fora do plano é defeito.
