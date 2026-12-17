# Direção de edição a partir da referência

O objetivo é reproduzir a lógica da edição com novos materiais. Se a pessoa pedir só montagem e já houver takes, mantenha os cortes de voz aprovados e não gere nada no Flow. Se pedir outra gravação, leia também [avatar](avatar.md).

## Diagnóstico visual e sonoro

1. Para referências novas, trate cada vídeo separadamente. Se Rea Video estiver disponível, siga a skill dele ou confira a versão com python -m rea_video --help. Exemplo econômico local em pasta privada com FFmpeg e FFprobe disponíveis:

       python -m rea_video decompose video.mp4 -o analise --lang en --no-vlm --no-ocr --no-asr --no-stems --no-speakers --no-moments
       python -m rea_video summary analise/breakdown.json

   Confira opções na versão instalada. Sem OCR, ASR ou separação, leia letras nas imagens, use a transcrição disponível e escute o áudio. Alguns componentes podem baixar pesos. Sem Rea, use scripts/quadros.py, scripts/prancha.py e scripts/frames.py. Não envie a peça para provedores externos sem autorização. Não chame detecção de cortes de análise de identidade, origem ou conversão.
2. Releia a abertura, o meio, a virada e a conclusão em contexto. Examine a sequência antes, durante e depois de cada troca relevante. Corrija cortes falsos por flashes, gestos ou texto. Em VSL, separe a tela final estática do tempo de fala. Para o catálogo existente veja [medições e combinações](ritmos.md) e apenas as fichas pertinentes de [estilos](estilos.md).
3. Em cada ficha anote estética (textura, contraste, hierarquia e posição), movimento (objeto, trajetória, entrada e repouso), câmera (distância, eixo e retorno), ritmo (duração dos planos e pausa), áudio (palavra, silêncio e efeito). Registre em que sílaba uma demonstração substitui o rosto e o que traz a pessoa de volta. Não transforme média ou mediana em metrônomo.

## Montagem de GC, orgânico e VSL

- Escolha uma referência principal por função narrativa. Escolha uma secundária para uma lacuna concreta, como comparação ou prova. Combine por blocos e preserve a mesma tipografia e tratamento sonoro. Não aplique todas as técnicas ao mesmo tempo.
- Defina o visual pela referência e pelo ambiente filmado. A página informa oferta e produto. Use a paleta da página nos gráficos apenas se o briefing ou a direção pedirem. Preserve capa e telas reais. Defina o que acontece sem texto antes de desenhar gráficos.
- No mapa de fala, marque as palavras que nomeiam lugar, objeto, tarefa, valor ou resultado. Para cada uma decida se o melhor plano é pessoa, ação filmada, tela real, diagrama ou silêncio. Anote arquivo, ponto de entrada, saída, palavra de retorno e direito de uso. Quando houver ações importantes numa edição dinâmica, obtenha filmagens de apoio compatíveis, mesmo se só tiver recebido o apresentador, salvo restrição do usuário. Confira a licença do clipe individual para anúncios. Se necessário, peça ativos ou use ilustração claramente identificada. Um zoom no mesmo rosto não conta como B-roll.
- Leve a voz contínua para o plano de cobertura. Mostre o ato acontecendo, não uma miniatura decorativa. Retorne ao rosto em reação, objeção ou pergunta. Conserve tempo para examinar a prova. Não passe imagens genéricas por clientes reais. Varie enquadramento com motivação, preserve mãos e olhos e só divida a tela se ambos os lados forem legíveis.
- Para números, mostre uma operação por vez e identifique hipótese, período e unidade. Para produto digital, mostre o trecho interno que responde à pergunta, depois a capa e a ação seguinte. Evite legenda repetindo um painel idêntico. Preserve a fala integral no SRT.
- Compare início, trecho mais longo de fala e CTA com as referências. Se retiradas as legendas restar quase só a mesma pessoa apesar de a fala descrever ações, refaça o mapa de apoio. Se as imagens não explicarem as palavras ou a tela estiver sobrecarregada, simplifique. Ouça as emendas com fones. Marque limitações de música, timbre e sincronismo.

## Exemplo de decisão de edição

Para a dúvida entre cadastro e empresa, U1 conduz a demonstração e U2 organiza os números. A assinatura entra no verbo abrir. Uma tomada real de consultório situa o exemplo. O gasto corta para a calculadora. A conta ganha a tela até o espectador conferir o resultado. A pergunta final devolve a câmera ao apresentador. O material do produto entra só quando a fala oferece o guia. Troque todas essas imagens se a oferta mudar.
