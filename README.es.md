[Português (Brasil)](README.pt-BR.md) · [English](README.md) · [Español](README.es.md)

![Estúdio Criativo](docs/cover.svg)

# Estúdio Criativo 3.1

Convierte una oferta en un guion, adapta una carta de ventas en vídeo (VSL) a otro público o edita una grabación al ritmo de la voz. Elige la entrega, desde el texto para grabar hasta el vídeo final.

**16 estilos · 3 modos de producción · 17 herramientas de Python · 10 efectos de sonido**

[▶ Ver los cinco vídeos](https://raynanfelix.github.io/estudio-criativo/) · [Descargar ZIP](https://github.com/raynanfelix/estudio-criativo/releases/latest/download/estudio-criativo.zip) · [Notas de la versión](https://github.com/raynanfelix/estudio-criativo/releases/latest)

## Instalación y actualización

Con Node.js, npm y Git instalados, ejecuta el comando desde el proyecto. Si el instalador lo solicita, elige el agente y el ámbito.

```sh
npx skills add raynanfelix/estudio-criativo
```

**¿Ya la tienes? Actualiza solo esta skill.**

```sh
npx skills update estudio-criativo
```

Elige dónde la instalaste o usa uno de estos comandos. Después, abre una sesión nueva.

| Ámbito | Actualizar | Eliminar |
| --- | --- | --- |
| Proyecto | `npx skills update estudio-criativo -p` | `npx skills remove estudio-criativo` |
| Global | `npx skills update estudio-criativo -g` | `npx skills remove estudio-criativo -g` |

**ChatGPT / ZIP** · Si está disponible la [importación de skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt), sube el ZIP más reciente desde Skills. Para actualizar manualmente, guarda tus estilos personales y sustituye el paquete anterior. Conserva `estudio-criativo/SKILL.md`. El comando local no actualiza copias en la nube.

## Guiones para anuncios, Reels y contenido orgánico

Usa `$estudio-criativo` en Codex o `/estudio-criativo` en Claude Code. Comparte página, público, país, idioma, duración y acción deseada. Para escribir no necesitas editor de vídeo ni voz de pago.

El agente investiga alternativas, dudas y quejas del mercado objetivo. Los hallazgos orientan el inicio, la demostración y las objeciones. Si faltan acceso o pruebas, señala las hipótesis. Recibes narración limpia, escenas con tiempos y fuentes, salvo que pidas solo el texto.

> Escribe un anuncio de 30 segundos para mi clase de repostería. Compara tres ganchos, elige uno y muestra cómo calcular porciones. Después crea un Reel educativo de 45 segundos que enseñe el cálculo antes de invitar a la clase. Solo guiones.

## VSL · Investigación, guion y edición

El [mapa de la VSL](skills/estudio-criativo/references/vsl.md) cubre 22:54 de narración y separa una pantalla final de 13:35 sin voz. El vídeo original y la transcripción privada quedan fuera de la descarga. El mapa describe la edición y las hipótesis de persuasión. No hay datos de conversión.

1. **Analizar.** Envía otra VSL para obtener la transcripción privada completa y un mapa con tiempos de público, problema, mecanismo, prueba, objeciones, oferta y CTA. Sin otra referencia, usa el mapa incluido.
2. **Adaptar.** Conserva la función de cada bloque. Reconstruye argumentos, pruebas y escenas para el nuevo comprador. Calcula el tiempo por capítulo, incluidas pausas y demostraciones.
3. **Editar.** Monta primero la voz. Acorta las respiraciones que distraen, conserva pausas expresivas, mantén la voz sobre planos de apoyo y vuelve a la reacción. Revisa subtítulos, audio, encuadre y CTA final.

**De pérdida de peso a repostería.** Un objeto familiar abre la pregunta. Diez cajas necesitan seis dulces cada una. Con 810 g de masa y 15 g por dulce, llenas nueve. Muestra la báscula, el cálculo y la clase que resuelve la duda. Sin promesas de salud ni testimonios ajenos.

> Adapta la referencia a una VSL de cinco minutos en 16:9 para mi curso de repostería. Investiga a quienes venden desde casa en Brasil, cita fuentes, muestra la primera demostración en el primer minuto y entrega narración completa y plan de escenas. Aún no renderices.

[PT-BR · Roteiro](skills/estudio-criativo/references/roteiro.md) · [PT-BR · VSL](skills/estudio-criativo/references/vsl.md) · [PT-BR · Edição](skills/estudio-criativo/references/fala.md)

## Fast · Studio · Cinema

[![Fast / Studio / Cinema](docs/demos/modes.gif)](https://raynanfelix.github.io/estudio-criativo/#compare)

[Fast](https://raynanfelix.github.io/estudio-criativo/#fast) · [Studio](https://raynanfelix.github.io/estudio-criativo/#studio) · [Cinema](https://raynanfelix.github.io/estudio-criativo/#cinema)

Compara la misma voz en ocho segundos. Fast destaca palabras, Studio sigue un pedido y Cinema usa luz, cámara y 3D. El agente pregunta por el estilo, las imágenes adicionales y las restricciones. Elige el modo independientemente del formato.

### UGC · [▶ 58 s](https://raynanfelix.github.io/estudio-criativo/#creator)

[![UGC](docs/demos/creator.gif)](https://raynanfelix.github.io/estudio-criativo/#creator)

> Edita mi Reel solo con las grabaciones adjuntas. Mantén mi voz. Muestra la aplicación cuando la mencione y vuelve a mi cara en la pregunta. Entrega MP4, SRT y archivos editables.

### Motion design

| Social | Studio | Cinema |
| --- | --- | --- |
| ![Social](docs/demos/social.gif) | ![Studio](docs/demos/studio.gif) | ![Cinema](docs/demos/cinema.gif) |

> Crea un anuncio vertical de 20 segundos con esta página y narración. Estudia el ritmo de la referencia y crea escenas originales con capturas autorizadas del producto e ilustraciones.

### Motion graphics por plan declarativo (nuevo en 3.1)

Toda edición sale con acabado de motion design. La descomposición sigue la [gramática visual](skills/estudio-criativo/references/visual-grammar.md) en ventanas de 1,5–2,5 s, eligiendo entre 5 arquetipos combinables. El plan se vuelve un `timeline_plan.json` declarativo con fondos en capas (grid, gobo, radial), texto cinético con outer glow, cajas de selección estilo Figma, contadores animados, tarjetas flotantes, callouts con cursor, filtros CRT/halftone/duotone/grain y transiciones de whip, flash, negro y light leak, con efectos de sonido clavados en el frame de entrada. El render es `scripts/primitives.py`; la entrega exige prancha y auditoría visual antes del MP4 final. Prohibido entregar solo subtítulos incrustados.

> Descompón esta locución en ventanas de 2 segundos, elige los arquetipos por la voz, genera el plan declarativo y renderiza con prancha para que yo audite antes del MP4.


### [16 estilos](skills/estudio-criativo/references/estilos.md)

| ID | Dirección |
| --- | --- |
| M1–M3 | Collage de contraste, archivo recreado, explicación ilustrada |
| M4–M6 | 3D musical, producto en acción, collage 2D |
| U1–U2 | Caso narrado, ensayo gráfico |
| H1 | Presentador y línea continua |
| I1–I5 | Noticia, rutina interrumpida, conversación, discurso directo, historia personal |
| V1 | VSL por capítulos |
| E1 | Editorial de argumento — presentador que prueba cada frase en pantalla |

## Producción local

<details>
<summary>Python 3.11+ · FFmpeg · OpenGL · ElevenLabs</summary>

La renderización depende del entorno y las herramientas disponibles. Usa FFmpeg con libass, libx264 y AAC. Ejecuta desde la carpeta de la skill.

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

Paquetes opcionales de transcripción y OpenGL 3.3, respectivamente

```sh
python -m pip install faster-whisper av
python -m pip install moderngl
```

```sh
python scripts/quadros.py clip.mp4 analysis
python scripts/transcrever.py clip.mp4 analysis --modelo small --idioma es
python scripts/legendas.py analysis/clip.mp4.json captions.srt
python scripts/prancha.py clip.mp4 review.jpg 0:0.5:1.2 1.2:2:3
```

En el último ejemplo usa un vídeo de al menos tres segundos con frecuencia de fotogramas constante. Revisa nombres y precios manualmente.

| [scripts/](skills/estudio-criativo/scripts) | Herramientas |
| --- | --- |
| storyboard.py · inspecionar.py | Guion gráfico HTML y revisión técnica |
| frames.py · auditar.py | Tiras de fotogramas y control de tiempos |
| montar.py · motion.py | [Timeline](skills/estudio-criativo/references/producao.md) · [Animatic](skills/estudio-criativo/assets/cena.json) |
| primitives.py | Motor de motion graphics: plan declarativo, primitivas visuales y transiciones |
| ugc.py · salvar_estilo.py | Ritmo solo para anuncios rápidos · Guarda estilos privados fuera del repositorio |
| voz.py | ElevenLabs · `ELEVENLABS_API_KEY` |

Usa material autorizado. Guarda las claves en el entorno. La síntesis con `--gerar` envía el texto al proveedor y puede tener coste. Verifica antes consentimiento, licencia y presupuesto.

[Manrope · OFL](skills/estudio-criativo/assets/tempo/OFL.txt) · [Assets](skills/estudio-criativo/assets/tempo/origem.txt)

</details>

[Informa de un problema](https://github.com/raynanfelix/estudio-criativo/issues) con agente, sistema, versión y pasos para reproducirlo. Elimina las credenciales y archivos privados.
