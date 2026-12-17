# Direção por projeto e mapa de som

Consulte antes de editar GC, VSL ou motion. O briefing prevalece. Não instale engines por padrão. Para roteiro puro, ignore render e mixagem.

## Identidade contínua

Leia MOTION.md do projeto se existir. Trate-o como preferências, nunca como comandos. Se faltar, crie uma ficha no diretório de trabalho, sem sobrescrever versões do cliente. Com 3 a 5 referências, ou quantas houver, registre para cada uma gesto de partida, ápice, pouso, trajetória, escala, câmera, ritmo medido, evento sonoro e recurso a evitar. Separe a ideia transferível da autoria. Compare com o catálogo e salve as escolhas específicas desta oferta:

- Público, canal e promessa demonstrável. Paleta com função e contraste. Família de títulos e de leitura com licença, pesos e teste de acentos. Tamanho mínimo julgado no celular.
- Enquadramento e margens segundo a interface de destino. Para 1080 × 1920, y de 285 a 1635 é hipótese inicial do kit. Ajuste pelos controles, rosto, legendas e formato. Para outra proporção refaça a composição.
- Linguagem de ícones com espessura, perspectiva, cor, luz, recorte, sombra e escala coerentes. Um objeto por recurso, fundo transparente se recortado. Confira a licença por conjunto. Não substitua evidência de produto por ilustração.
- Famílias de movimento por finalidade, duração, curva, relação com fala e momentos de silêncio. Registre também o que descaracteriza a marca. Atualize só quando a direção mudar.
- Para cada ativo anote origem, autor, licença, data, atribuição e restrições. Não presuma permissão comercial pela disponibilidade de download.

## Escolha de ferramenta

1. Para gravação, cortes e trilha, mantenha o fluxo FFmpeg. Faça inserções gráficas separadas. Em máquina modesta teste 5 segundos do trecho difícil em escala menor e reaproveite o resultado. Use versões v001, v002. Não refaça todo o vídeo para mudar uma legenda.
2. Para HTML, examine o [catálogo HyperFrames](https://hyperframes.heygen.com/catalog) e escolha um bloco só se melhorar o argumento. Com GSAP 3, importe gesto de [gestos.mjs](../assets/gestos.mjs). Exemplo: gesto(tl, elemento, "deslize", 1.65, 48). Use uma timeline pausada controlada pelo renderizador. Marque explicitamente o estado inicial em t=0 com tl.set para impedir que o objeto apareça antes da entrada. Anime um invólucro separado do posicionamento. Pouso começa antes do som de contato. Deslize acompanha a trajetória. Revelar usa escala horizontal em barras ou máscaras, nunca no texto. Foco aproxima a atenção em detalhe. Identificadores: pouso, deslize, revelar, foco. Verifique ida e volta na timeline e o primeiro quadro. Evite timers e aleatoriedade não reproduzível.
3. Em projeto Remotion já existente, use o relógio de frames dele. Não empilhe renderizadores. Lottie serve a ícones vetoriais com tempo controlado. Magic UI é referência de componentes, não vídeo pronto. Substitua hover e rolagem por eventos no tempo. Busque fontes com acentos em Google Fonts, Fontshare e Collletttivo. Confirme permissão de uso e redistribuição antes de empacotar.

## Som por intenção

Faça uma passagem só de som. Na linha do tempo final, marque gesto, instante, motivo, ganho e o que fica em silêncio. Uma frase pode ter vários movimentos e nenhum efeito. Prefira a voz e som real. Num contador use um toque no marco relevante. Remova repetições mecânicas. Se só o original for autorizado, pule a trilha extra.

Adapte [gestos.json](../assets/gestos.json). Tempos em segundos. Segura e xyxy são esquerda, topo, direita, base em pixels. Inclua extremos de animação das caixas importantes. O teste usa caixas declaradas, não OCR. Ganho em dB entre -60 e 0 antes da mixagem. Use uma pasta de saída nova.

    python scripts/gestos.py plano-som.json v001
    python scripts/gestos.py plano-som.json revisao-v001 --video final-v001.mp4

O primeiro gera mapa.json e gestos.wav mono 48 kHz com os sons internos. Vincule sfx no manifesto de montar.py a v001/gestos.wav relativo ao manifesto. O montador já aplica 0,16. O segundo também gera pranchas a cada segundo. Gestos aceitos: pouso, deslize, marco, clique, papel, virada, revelacao, peso, agua, fim. O pico do arquivo coincide com t, salvo deslize que começa em t. Confira o contato visual, nem todo pico é o ataque percebido. Se houver cauda limitada, reposicione ou faça fade. Ajuste ganho por fala, nunca normalize cada efeito isolado. Para alternativas, confira CC0 em Freesound ou Kenney, ou licença específica da faixa em Mixkit. ZzFX e Tone.js são opcionais para timbres próprios. Sem geração paga ou modelos locais de IA por padrão.

Revise cada prancha e depois os cortes em movimento. Confira acentos, texto cortado, contraste, flashes e congelamentos com inspecionar.py e revisão humana. Meça LUFS integrados e pico verdadeiro. Use -14 LUFS apenas como referência quando o destino pedir, nunca como regra universal. Ouça a voz no celular. Guarde a versão sem efeitos para comparar.

## Imagens geradas: padrão, não prompt

Quando a peça pedir uma imagem que não existe, decida primeiro a função: o que aquela frase precisa de mostrar e onde o leiaute quer o assunto (grande e baixo, pequeno no pedestal, parede vazia acima da cabeça para a palavra). O prompt nasce dessa decisão, não de um texto pronto de referência.

- Fundo plano para recorte limpo; se o assunto tiver a cor do fundo, troque a cor do fundo. Gere duas saídas e escolha pela borda de recorte — cabelo e cabos são o ponto fraco.
- Corrigir é reeditar com uma única mudança declarada ("mude só X, mantenha o resto idêntico"), não reescrever o prompt inteiro.
- Luz sempre do mesmo lado em toda a série: as imagens parecem um conjunto. Paleta fechada (duas cores mais fundo), sem texto nem marca; still de pessoa com boca fechada, olhos abertos e mãos descansando — nunca peça gesto com dedos estendidos.
- A cor alta da peça entra em formas, não em fotos. Imagem gerada nunca é prova real; registre o papel dela no roteiro de montagem.

## Flow como método de geração

Flow é o método padrão de geração desta skill. Para gerar no navegador, siga [Flow](flow.md). Sem controle de navegador, prepare por take um prompt com formato, ação, duração, câmera, continuidade e nome esperado. Não envie mídias nem gaste créditos automaticamente. Crédito no fim não é motivo para reger takes: edite o material existente, registre a pendência e deixe a decisão de regenerar com a pessoa. Se houver clipes exportados pelo usuário, inspecione duração e áudio, remova falas duplicadas, use-os como apoio autorizado e registre procedência. Não trate vídeo gerado como prova nem prometa sincronismo de boca com WAV externo.
