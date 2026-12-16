# Produção portátil

Execute na raiz da skill ou substitua os caminhos por absolutos. Guarde originais e versões em pastas privadas separadas de renders. Não inclua tokens nos caminhos, comandos, logs, ZIPs ou edições. Scripts usam Python 3.11+ e aceitam espaços e acentos. Verifique dependências antes de instalar. Prefira um ambiente isolado e reaproveite as ferramentas presentes.

- Transcrição local: faster-whisper, av, numpy. Cache do modelo small é reutilizável. Use --cache para definir onde guardar os modelos.
- Imagem, motion e montagem: Pillow e FFmpeg recente com libass, libx264 e AAC. Se não houver binário no PATH use imageio-ffmpeg. O montador usa a leitura de filtro por arquivo do FFmpeg moderno (-/filter_complex). Testado com FFmpeg 9. Renderize os capítulos separadamente para não redecodificar material grande.
- Se o ambiente ChatGPT não permitir execução, ofereça um projeto local com comandos e arquivos ou use o recurso de vídeo disponível. Instalar uma skill no Codex não habilita automaticamente ferramentas no ChatGPT ou em outros agentes.

## Voz, edição e relógio

Preserve voz própria do take quando couber. Se o pedido exige voz nova e a conta ElevenLabs está conectada, use o conector disponível ou ELEVENLABS_API_KEY no ambiente. Não solicite chave em mensagem. A implementação em scripts/voz.py segue https://elevenlabs.io/docs/api-reference/text-to-speech/convert-with-timestamps e https://elevenlabs.io/docs/api-reference/voices/search.

1. python scripts/voz.py --listar consulta o catálogo da conta. Selecione duas ou três candidatas com idioma, região, pronúncia e interpretação adequados. Ouça prévias licenciadas se disponíveis. Compare naturalidade das pausas, sibilância e pronúncia de termos e valores locais. Não escolha pela popularidade nem afirme ter ouvido vozes indisponíveis. Evite imitação de pessoas. Se a conta não existir, use áudio fornecido ou voz local autorizada. Se só houver guia de tempo, marque a prévia sem locução como provisória.
2. python scripts/voz.py --texto fala.txt --voz ID --saida voz.mp3 informa caracteres sem enviar texto. Use --modelo para escolher um modelo de fala disponível à conta e compatível com o idioma. --idioma só para modelos que aceitem o código. Confirme a autorização de envio e o orçamento antes de gerar. Acrescente --gerar para uma solicitação com timestamps. Não repita automaticamente em falha. Fracione VSL por capítulos, preserve timbre e velocidade e regenere somente o trecho afetado. Se incerto, avalie uma frase curta antes de gastar o roteiro inteiro. O retorno é MP3 e JSON com palavras. Não cobra uma segunda transcrição.
3. Para fala gravada: python scripts/transcrever.py take.mp4 analise --idioma pt --modelo small. Omita idioma para detectar. Para economia CPU use --threads 4. --lote 3 acelera, mas pode pular vozes. Revise aberturas, hesitações, trocas de locutor, sotaque, palavras com baixa confiança, buracos maiores que 1,5 s, nomes e preços. Reprocesse intervalos duvidosos ou corrija por escuta. Se o áudio for cortado, remapeie os tempos. Não sincronize com a estimativa de leitura.
4. Faça uma base JSON com intervalos na fonte, seguidos de apoios e efeitos no relógio final. Tempos em segundos, caminhos relativos ao arquivo da timeline. Exemplo:

~~~~json
{"base":"take.mp4","tamanho":[1080,1920],"fps":30,"cortes":[[0.4,4.1],[6.2,12.1]],"apoios":[[1.1,2.6,"produto.jpg"],[4.5,6.2,"demo.mp4"]],"legendas":[[0.1,1.2,"Quanto custa?"]],"sfx":"efeitos.wav"}
~~~~

5. python scripts/legendas.py analise/take.mp4.json edicao --timeline base.json grava edicao.json com novas legendas e edicao.srt. Use a mesma pasta da base. Sem --timeline, gera só dados de legendagem e SRT no tempo original. Revise quebras e durações no JSON e SRT, sem separar artigo do nome. Intervalos precisam ser crescentes e sem sobreposição. Um take de apoio usa só a imagem, desde o início, cobrindo a tela. Recorte-o antes se necessário. O campo sfx é opcional e espera faixa já sincronizada. Use encaixe igual a conter para letterbox. Para reframing com tracking e elementos complexos use composição específica.
6. python scripts/montar.py edicao.json rascunho.mp4 --rascunho. Revise e rode sem a opção para final.mp4. Requer base com áudio e vídeo. Trate o rascunho como ensaio de montagem. Use alvo de mixagem -14 LUFS e teto -1,5 dBTP, confira nível real na saída. Se usar o kit Remotion existente, aproveite os componentes de legenda, enquadramento, stickers, gráfico e transições em um projeto separado. Valide TypeScript e renderize primeiro em escala reduzida. Não dependa do projeto modelo, da conta ou dos arquivos de um criador.

## Motion sem take

Crie direção e assets novos. Para composições 2D baratas, copie assets/cena.json ao projeto. É uma única batida de demonstração, não um estilo obrigatório. Forneça capa.webp e titulo.ttf próprios ou atualize os nomes. Execute python scripts/motion.py cena.json rascunho.mp4 --rascunho e depois sem --rascunho. O campo voz opcional aponta para o áudio relativo ao JSON. Defina duracao a partir dele para não cortar a voz. Defina fps e tamanho pelo canal. Camadas na ordem de fundo para frente. Cada pose tem [segundo absoluto, centro x, centro y, largura, graus, opacidade 0–1]. Interpolação suave. Para overshoot acrescente uma pose curta passando do alvo antes de assentar. Para lettering use texto, fonte, cor e placa opcional. Não deixe nova composição inteira baseada em um só cartão. Para traços, máscaras, recortes, animações de objetos, movimento 3D e gráficos específicos escreva as cenas em código dedicado ou Remotion. Para sequência longa renderize por blocos com as mesmas configurações e remonte sem reencodar quando possível.

## Revisão

Confirme duração, taxa de quadros e faixas no arquivo gerado. Use python scripts/quadros.py final.mp4 revisao e examine miniaturas. Ouça em particular os cortes de respiração e comandos finais. Se houver falha, renderize o trecho e substitua, sem repetir chamadas pagas. Entregue master MP4 H.264 yuv420p com áudio AAC, SRT e um projeto que possa ser reproduzido. Se necessário faça cópia leve. A validação técnica e o gosto do usuário são diferentes da confirmação de conversão.
