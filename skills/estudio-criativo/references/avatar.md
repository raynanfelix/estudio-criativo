# V3 · Remodelagem com avatar

Ao receber vídeo para remodelar, ofereça no briefing a opção de avatar novo, manter apresentador autorizado ou motion sem apresentador. Não substitua o rosto automaticamente. Este módulo prepara material, variações, áudio e comando local. Para Flow use o navegador conectado conforme o guia específico. Nunca informe que um render foi produzido com base em um plano.

## Diagnóstico privado

1. Use scripts/transcrever.py com faster-whisper e av em ambiente próprio, ou reaproveite o JSON correspondente. Rode a partir da raiz da skill, sempre com diretórios novos. Mantenha material do cliente fora da skill.
   
   python scripts/transcrever.py video.mp4 fala --modelo small
   python scripts/avatar.py analisar video.mp4 fala/video.mp4.json estudo

2. Todos os quadros são decodificados para diferença visual. As imagens salvas são amostras e mudanças candidatas. Examine as imagens com visão, volte ao vídeo nos cortes, gestos e dúvidas, use scripts/frames.py para inspeção granular. Não confunda detecção de mudança com compreensão automática. Verifique duração, áudio e transcrição. Separe apresentador, produto, voz fora de quadro, sobreposições e B-roll. Em múltiplos falantes, separe papéis antes de escolher o principal. Descreva enquadramento, figurino, estágio de vida aparente amplo, postura, olhar, cenário, câmera, luz, energia, cadência e alternância de planos. Não identifique a pessoa.
3. Entregue copy.txt com correções marcadas à parte. Mapeie tempos de hook, corpo, prova e CTA. Preserve o original privado. Separe texto já aprovado de alegações sem prova.

## Continuidade do elenco

Antes da imagem, registre no projeto uma comparação entre o original e o proposto. Marque o que fica fixo (função narrativa, formalidade, roupa, acessórios, cenário, luz, posição, altura da câmera e gestos), o que muda (rosto original fictício e atributos solicitados) e o que é incerto. Se o pedido for mais jovem, não troque terno por roupa casual ou escritório por cozinha. Para uma profissional em consultório, mantenha o consultório e o figurino observável. Não deduza profissão só pela roupa. Não invente nome, registro, cargo, endosso ou relato pessoal. Compare o retrato pronto com essa lista e corrija desvios antes do upload. Reaproveite a mesma matriz em todas as cenas da pessoa. Mostre alternativas que preservem a função, sem repetir perguntas respondidas.

## Briefing após diagnóstico

Pergunte em um bloco, aproveitando escolhas já dadas.
- Qual direção de elenco? Apresente três opções concretas de personagem fictício adulto, incluindo ajustes de faixa etária, apresentação, cabelo, roupa e ambiente. Ofereça voz, idioma e sotaque. Evite reproduzir identidade, rosto ou voz de terceiros. Só use retrato e voz reais com autorização. Não atribua experiência real a um ator sintético.
- Quer manter a copy autorizada, trocar só o gancho ou reescrever para outra oferta? Mostre a divisão exata. Ao mudar produto, verifique novamente provas e condições. Para copy de terceiros sem licença, use a estrutura com redação original.
- Quantas versões? Um piloto, pares de avatar e hook, só hooks, só avatares ou matriz? Cinco pares geram cinco vídeos, cinco por cinco geram 25. Para medir qual variável causou diferença, mantenha a outra constante. Não expanda a quantidade por padrão.
- Estilo, canal, duração, restrições de material e limite de gasto? Pergunte por demonstrações do produto. Sem resposta prepare apenas um plano local, sem custo externo.

## Produção e custos

Com Google Flow, siga [geração por navegador](flow.md) para fala nativa. Nesse caso ignore as rotas alternativas de voz externa e modelo local. Faça o UGC bruto no Flow e toda a edição na montagem. Entregue também a versão limpa.

Use [roteiro](roteiro.md), [mapa VSL](vsl.md) e [remodelagem](remodelar.md). Para pares, adapte [exemplo de lote](../assets/avatar-lote.json). Cada entrada recebe um hook e um elenco distintos. Voz é rótulo até seleção real. Para teste de variável isolada ou matriz, planeje manualmente com IDs e mantenha a variável fixa. O comando lote cobre apenas pares.

    python scripts/avatar.py lote plano.json fila

Gere um retrato original por personagem com a ferramenta de imagem disponível, iluminação plausível, boca visível, dentes naturais, mãos longe da boca, olhos em foco e margem para legenda. Fixe arquivo mestre, figurino, luz, fundo, lente, voz e configurações por variante. Evite usar o print como textura do rosto. Aprove um take curto com articulação e pausa antes de multiplicar. Não converta uma imagem estática em falso talking head por zoom.

Priorize gravação autorizada ou áudio local. Para voz nova, consulte conectores conforme a skill, respeitando pedidos de não conectar. Não envie mídia privada ou gaste créditos sem autorização. Crie uma locução contínua por voz. Reutilize o corpo e CTA em áudio apenas quando voz, ritmo e transição permitirem. Guarde master WAV mono PCM16. Para cortes, use o áudio FINAL seco, sem música, e escolha o limite consultado do modelo. Exemplo com teto hipotético de dez segundos:

    python scripts/avatar.py dividir voz.wav partes --limite 10

O algoritmo busca pausas de 80 ms ou mais. Ouça as bordas, confira com tempos de palavras e regrave se necessário. Não prossiga com sílaba cortada. O número de takes depende das pausas. Quando o modelo aceitar áudio inteiro, prefira gerar sem cortes.

### Opção local experimental

[OpenTalker/SadTalker](https://github.com/OpenTalker/SadTalker) exige ambiente separado e pesos. Confirme licenças de cada peso e dependência para anúncios. Para CPU faça prova de 3–5 segundos. Sem --executar grava apenas o comando. A execução exige instalação prévia e o interpretador desse ambiente.

    python scripts/avatar.py local /pasta/SadTalker retrato.png voz.wav previa --python /pasta/python
    python scripts/avatar.py local /pasta/SadTalker retrato.png voz.wav render --python /pasta/python --executar

### Outros provedores opcionais

Consulte a [documentação oficial](https://elevenlabs.io/docs/overview/capabilities/image-video) e ferramentas expostas pela conta. TTS e vídeo são capacidades distintas. Não suponha que opções do site estão no MCP ou no plano. Avalie Creatify Aurora se a API oferecer imagem e fala. Confirme duração, proporção, qualidade, custo por geração e retenção dos arquivos. Sem dados de custo ou suporte, pare em fila local. Nunca presuma que o serviço é gratuito.

Antes do lote, mostre número de variantes, takes, segundos faturáveis incluindo mínimos e teto de custo. Registre por take hash da imagem, áudio e parâmetros, ID remoto e status para retomar. Trate timeout consultando o ID antes de reenviar. Não repita cobrança automaticamente.

## Fechamento

Confira identidade visual, olhos, boca, dentes, mãos e estabilidade entre takes. Rejeite deriva e discrepância de tempo. Monte com o master contínuo, descarte áudio duplicado e use [montagem por fala](fala.md). Faça pontes nos cortes com captura do aplicativo, ação de produto ou motion útil. Evite transições repetidas. Para economizar, renderize só fala visível quando houver cobertura aprovada. Confira início, meio e fim de cada trecho com som. Entregue conforme [revisão](revisao.md), incluindo tabela avatar × hook × versão, arquivos, custos e problemas. Não publique automaticamente.
