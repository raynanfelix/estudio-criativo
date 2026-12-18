[Português (Brasil)](README.pt-BR.md) · [English](README.md) · [Español](README.es.md)

![Estúdio Criativo](docs/cover.svg)

# Estúdio Criativo 3.1

Transforme uma oferta em roteiro, adapte uma carta de vendas em vídeo (VSL) para outro público ou edite uma gravação no ritmo da fala. Você escolhe a entrega, do texto para gravar ao vídeo final.

**16 estilos · 3 modos de produção · 17 ferramentas Python · 10 efeitos sonoros**

[▶ Assistir aos cinco vídeos](https://raynanfelix.github.io/estudio-criativo/) · [Baixar ZIP](https://github.com/raynanfelix/estudio-criativo/releases/latest/download/estudio-criativo.zip) · [Notas da versão](https://github.com/raynanfelix/estudio-criativo/releases/latest)

## Instalação e atualização

Com Node.js, npm e Git instalados, rode na pasta do projeto. Se o instalador perguntar, escolha o agente e o escopo.

```sh
npx skills add raynanfelix/estudio-criativo
```

**Já instalou? Atualize só esta skill.**

```sh
npx skills update estudio-criativo
```

Escolha onde instalou ou use um dos comandos abaixo. Depois, abra uma nova conversa.

| Escopo | Atualizar | Remover |
| --- | --- | --- |
| Projeto | `npx skills update estudio-criativo -p` | `npx skills remove estudio-criativo` |
| Global | `npx skills update estudio-criativo -g` | `npx skills remove estudio-criativo -g` |

**ChatGPT / ZIP** · Se houver [importação de skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt), envie o ZIP mais recente pelo menu Skills. Para atualizar manualmente, salve seus estilos pessoais e substitua o pacote anterior. Preserve `estudio-criativo/SKILL.md`. O comando local não atualiza cópias na nuvem.

## Roteiros para anúncios, Reels e conteúdo orgânico

Use `$estudio-criativo` no Codex ou `/estudio-criativo` no Claude Code. Envie página, público, país, idioma, duração e ação desejada. Para escrever, você não precisa de editor de vídeo nem de voz paga.

O agente pesquisa alternativas, dúvidas e reclamações no mercado de destino. Os achados orientam a abertura, a demonstração e as objeções. Sem acesso à pesquisa ou provas, ele sinaliza hipóteses. Você recebe fala limpa, cenas com tempos e fontes, salvo se pedir só o texto.

> Escreva um anúncio de 30 segundos para minha aula de confeitaria. Compare três ganchos, escolha um e mostre como calcular porções. Depois faça um Reel educativo de 45 segundos que ensine a conta antes de convidar para a aula. Só roteiros.

## VSL · Pesquisa, roteiro e edição

O [mapa da VSL](skills/estudio-criativo/references/vsl.md) cobre 22min54s de fala e separa a cartela final de 13min35s sem voz. O vídeo original e a transcrição privada ficam fora do download. O mapa descreve a edição e as hipóteses de persuasão. Não há dados de conversão.

1. **Analisar.** Envie outra VSL para obter transcrição privada completa e mapa com tempos de público, dor, mecanismo, prova, objeções, oferta e CTA. Sem outra referência, use o mapa incluído.
2. **Adaptar.** Preserve a função de cada bloco. Reconstrua argumentos, provas e cenas para o novo comprador. Cronometre o roteiro completo por capítulo, reservando pausas e demonstrações.
3. **Editar.** Monte a fala primeiro. Encurte respirações que atrapalham, mantenha pausas expressivas, continue a voz sobre imagens de apoio e volte na reação. Revise legendas, áudio, enquadramento e CTA final.

**De emagrecimento para confeitaria.** Um objeto familiar abre a pergunta. Dez caixas precisam de seis doces cada. Com 810 g de massa e 15 g por doce, você enche nove. Mostre a balança, a conta e a aula que resolve a dúvida. Sem promessas de saúde ou depoimentos emprestados.

> Adapte a referência para uma VSL de cinco minutos em 16:9 para meu curso de confeitaria. Pesquise confeiteiras que trabalham em casa no Brasil, cite fontes, mostre a primeira demonstração no primeiro minuto e entregue narração completa e plano de cenas. Ainda não renderize.

[PT-BR · Roteiro](skills/estudio-criativo/references/roteiro.md) · [PT-BR · VSL](skills/estudio-criativo/references/vsl.md) · [PT-BR · Edição](skills/estudio-criativo/references/fala.md)

## Fast · Studio · Cinema

[![Fast / Studio / Cinema](docs/demos/modes.gif)](https://raynanfelix.github.io/estudio-criativo/#compare)

[Fast](https://raynanfelix.github.io/estudio-criativo/#fast) · [Studio](https://raynanfelix.github.io/estudio-criativo/#studio) · [Cinema](https://raynanfelix.github.io/estudio-criativo/#cinema)

Compare a mesma voz em oito segundos. Fast destaca palavras, Studio acompanha uma encomenda e Cinema usa luz, câmera e 3D. O agente pergunta sobre estilo, imagens extras e restrições. Escolha o modo independentemente do formato.

### UGC · [▶ 58 s](https://raynanfelix.github.io/estudio-criativo/#creator)

[![UGC](docs/demos/creator.gif)](https://raynanfelix.github.io/estudio-criativo/#creator)

> Edite meu Reel só com as gravações anexas. Mantenha minha voz. Mostre o aplicativo quando eu citar e volte para meu rosto na pergunta. Entregue MP4, SRT e arquivos editáveis.

### Motion design

| Social | Studio | Cinema |
| --- | --- | --- |
| ![Social](docs/demos/social.gif) | ![Studio](docs/demos/studio.gif) | ![Cinema](docs/demos/cinema.gif) |

> Crie um anúncio vertical de 20 segundos com esta página e locução. Estude o ritmo da referência e monte cenas originais com capturas autorizadas do produto e ilustrações.

### Motion graphics por plano declarativo (novo em 3.1)

Toda edição sai com acabamento de motion design. A decupagem segue a [gramática visual](skills/estudio-criativo/references/visual-grammar.md) em janelas de 1,5–2,5 s, escolhendo entre 5 arquétipos combináveis. A decupagem vira um plano declarativo `timeline_plan.json` com fundos em camadas (grid, gobo, radial), texto cinético com outer glow, caixas de seleção estilo Figma, contadores animados, cards flutuantes, callouts com cursor, filtros CRT/halftone/duotone/grain e transições de whip, flash, preto e light leak, com efeitos sonoros cravados no frame de entrada. O render é `scripts/primitives.py`; a entrega exige prancha e auditoria visual antes do MP4 final. Proibido entregar apenas legenda queimada.

> Decupe esta locução em janelas de 2 segundos, escolha os arquétipos pela fala, gere o plano declarativo e renderize com prancha para eu auditar antes do MP4.


### [16 estilos](skills/estudio-criativo/references/estilos.md)

| ID | Direção |
| --- | --- |
| M1–M3 | Colagem de contraste, arquivo encenado, explicação ilustrada |
| M4–M6 | 3D musical, produto em ação, colagem 2D |
| U1–U2 | Caso narrado, ensaio gráfico |
| H1 | Apresentador e linha contínua |
| I1–I5 | Notícia, rotina interrompida, conversa, fala direta, história pessoal |
| V1 | VSL por capítulos |
| E1 | Editorial de argumento — apresentador que prova cada frase na tela |

## Produção local

<details>
<summary>Python 3.11+ · FFmpeg · OpenGL · ElevenLabs</summary>

A renderização depende do ambiente e das ferramentas disponíveis. Use FFmpeg com libass, libx264 e AAC. Execute na pasta da skill.

```sh
git clone https://github.com/raynanfelix/estudio-criativo.git
cd estudio-criativo/skills/estudio-criativo
python -m venv .venv
```

macOS / Linux · `source .venv/bin/activate`
PowerShell · `.\.venv\Scripts\Activate.ps1`

```sh
python -m pip install numpy pillow opencv-python-headless imageio-ffmpeg
```

Pacotes opcionais de transcrição e OpenGL 3.3, respectivamente

```sh
python -m pip install faster-whisper av
python -m pip install moderngl
```

```sh
python scripts/quadros.py clip.mp4 analysis
python scripts/transcrever.py clip.mp4 analysis --modelo small --idioma pt
python scripts/legendas.py analysis/clip.mp4.json captions.srt
python scripts/prancha.py clip.mp4 review.jpg 0:0.5:1.2 1.2:2:3
```

No último exemplo use um vídeo de pelo menos três segundos com taxa de quadros constante. Confira nomes e preços manualmente.

| [scripts/](skills/estudio-criativo/scripts) | Ferramentas |
| --- | --- |
| storyboard.py · inspecionar.py | Storyboard HTML e revisão técnica |
| frames.py · auditar.py | Tiras de quadros e conferência de tempos |
| montar.py · motion.py | [Timeline](skills/estudio-criativo/references/producao.md) · [Animatic](skills/estudio-criativo/assets/cena.json) |
| primitives.py | Motor de motion graphics: plano declarativo, primitivas visuais e transições |
| ugc.py · salvar_estilo.py | Ritmo só para anúncios rápidos · Salve estilos privados fora do repositório |
| voz.py | ElevenLabs · `ELEVENLABS_API_KEY` |

Use mídia autorizada. Mantenha chaves no ambiente. A síntese com `--gerar` envia o texto ao provedor e pode gerar cobrança. Confira consentimento, licença e orçamento antes.

[Manrope · OFL](skills/estudio-criativo/assets/tempo/OFL.txt) · [Assets](skills/estudio-criativo/assets/tempo/origem.txt)

</details>

[Relate um problema](https://github.com/raynanfelix/estudio-criativo/issues) com agente, sistema, versão e passos para reproduzir. Remova credenciais e arquivos privados.
