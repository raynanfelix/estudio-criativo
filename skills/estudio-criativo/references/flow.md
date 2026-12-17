# Google Flow pelo navegador

Use para geração solicitada no [Google Flow](https://flow.google.com/). A execução depende de controle de navegador disponível no agente e de sessão com acesso. A skill não inclui uma extensão nem autentica o usuário. Não use cookies, endpoints internos ou chaves. Se só pediram planejamento, gere a fila e pare.

## Preparar

Se já houver arquivos suficientes, monte localmente. Em nova produção use o Flow só para vídeo bruto, sem gráficos, música, cortes ou legendas. Para cada take, mantenha o retrato, figurino, timbre desejado, linguagem corporal e luz do anterior. Verifique se o resultado colou música ou alterou o timbre mesmo assim. Não encurte silenciosamente uma copy longa para caber no saldo. Indique a duração viável e diferencie um piloto do vídeo integral. Se não houver saldo, salve a fila e prossiga com o material existente.

Para remodelagem, consulte [avatar](avatar.md) para elenco, transcrição e variações. Para uma criação original basta a oferta e a direção pedida. Gere ou selecione imagem autorizada por take. Use personagem fictício, mantenha referências constantes, boca visível, espaço para legendas e um gesto executável. Evite promessas e depoimentos fictícios. Não envie gravações de referência, documentos ou o diretório inteiro. Use só os ativos autorizados para o Flow.

Guarde o plano ao lado das imagens em pasta privada. Exemplo de plano.json:

    {"formato":"Vertical 9:16","idioma":"português brasileiro","continuidade":"Mesma cozinha, rosto e avental. Tom de conversa.","takes":[{"id":"v01-t01","imagem":"inicio.png","segundos":8,"acao":"Olha para a lente e ergue a caixa.","fala":"Essa receita rendeu quantas caixas?"}]}

    python scripts/flow.py plano.json fila.json

O arquivo guarda prompts, hash e campos de acompanhamento. Não envia nada. Ajuste duração e tamanho da frase à interface real. Divida em pausas, reserve tempo para reação. Para falas nativas prefira uma tomada completa coberta por B-roll a várias vozes inconsistentes. Não trate descrição de fala como garantia de sincronismo com áudio externo.

## Operar e retomar

1. Use o navegador conectado escolhido pelo usuário. Abra ou retome o Flow, confirme sessão, saldo, modelo, áudio, proporção, duração e número de saídas conforme disponíveis. A interface muda. Não grave seletores, credenciais ou identificadores de conta no pacote. Se faltar login ou permissão de upload, siga o procedimento de transferência do navegador. Sem controle disponível entregue imagens e prompts prontos.
2. Se o agente sugerir uma operação cara, compare o modo manual antes de aprovar. Em projeto aberto, desative Agente do Flow se necessário e procure Vídeo → Frames → Início. Selecione a referência na biblioteca, confira saída única e observe o preço. Não autorize chamadas futuras indiscriminadamente. Use Animar imagem ou quadro inicial em vídeo. Anexe o arquivo do take pelo seletor permitido. Confira a miniatura e o recorte antes de enviar o prompt. Para teste, use uma saída e o saldo gratuito disponível. Se o usuário não autorizou cobrança, não assine, compre créditos ou mude para modo pago. Em lote, confira quantidade e custo acumulado dentro do limite autorizado.
3. Registre a chave e o estado em envio antes de gerar. Clique uma vez. Guarde o projeto e mude para processando quando a interface confirmar. Em desconexão ou demora confira histórico e saldo antes de retomar. Não reenvie tarefa incerta. Pare diante de bloqueio, limite ou custo inesperado. Não faça nova geração por erro de download.
4. Baixe o MP4 pelo controle visível para pasta privada. Anote arquivo e custo observado, deixando desconhecido o que não puder medir. Confira arquivo decodificável, duração, voz, idioma, palavras, rosto, mãos, boca, marcas e continuidade. Marque revisado ou falhou. Para séries, compare um piloto antes de prosseguir. Reaproveite os takes aprovados.
5. Use os tempos da fala obtida para [montar](fala.md) e [revisar](revisao.md). Mantenha a voz única, use páginas reais do produto como cobertura, acrescente CTA legível e entregue MP4, legendas e fontes. Se faltar vídeo, declare o bloqueio e entregue a fila. Publicar a skill não autoriza publicar mídias da pessoa.
