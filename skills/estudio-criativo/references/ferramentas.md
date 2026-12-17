# Storyboard e inspeção local

Python 3.11+, Pillow para storyboard, opencv-python-headless e FFmpeg recente ou imageio-ffmpeg para inspeção. Use caminhos absolutos para scripts fora da pasta atual. Execute em pasta privada de trabalho. Escolha nomes novos para os resultados. Sem execução local, produza as pranchas com ferramentas visuais disponíveis e indique quais verificações ficaram pendentes.

## Antes de renderizar

Prepare imagens locais autorizadas com composição, escala e formato previstos. Guarde-as na pasta do plano ou subpastas. Em Cinema, mostre três poses nas tomadas críticas. Em Fast, uma imagem por cena-chave basta. Para uma VSL longa, use um arquivo por capítulo com tempos locais a partir de zero e registre o deslocamento no plano geral. Os intervalos representam a montagem principal. Registre sobreposições no texto. Exemplo de plano.json:

~~~json
{"titulo":"O ponto de bordado","modo":"Studio","cenas":[{"de":0,"ate":2.4,"quadros":["inicio.jpg"],"acao":"A agulha entra no tecido","camera":"Macro fixo","som":"Fala original","origem":"Gravação do cliente, 4 s","gatilho":"Palavra ponto","transicao":"Corte no gesto"}]}
~~~

Execute python scripts/storyboard.py plano.json previa.html e abra o HTML local. Fast requer de, ate, quadros, acao, camera, som e origem. Studio adiciona gatilho e transicao. Cinema adiciona luz e fisica. Marque os planos críticos com "critica":true. O HTML embute as imagens, portanto tem a mesma privacidade das fontes. Não publique automaticamente. O script organiza as artes fornecidas. A criação das artes e o animatic são tarefas da produção.

## Após o render

Execute python scripts/inspecionar.py final.mp4 --duracao 8 --tamanho 720x1280 --saida revisao.json substituindo pelos alvos reais. Omita metas desconhecidas. Use --sem-voz só para saída intencionalmente sem áudio. O relatório mede o primeiro fluxo de vídeo e o primeiro de áudio sem alterar o arquivo. A duração está estimada por quadros/fps. Em cadência variável confira timestamps reais. LUFS e dBTP são medições de entrada, não metas universais. Quadros escuros, estáticos e pausas podem ser intencionais. Reabra os eventos antes de decidir. Repita a inspeção após corrigir. Finalize pela [revisão perceptiva](revisao.md).
