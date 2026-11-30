# Investigación: criaturas en vóxeles con estilo pixel art

**Lo que buscamos:** criaturas de fantasía oscura en vóxeles (cubitos 3D) que se lean como pixel art. Unos **25 cubitos de alto** en combate, una carta grande que se gira con el dedo, colores claros por partes y silueta reconocible. Estilo cercano a Slice & Dice, pero en 3D.

**Lo que hemos aprendido probando:**
- Los modelos 3D realistas (como el hombre lobo) dan mal resultado al reducirlos: su textura llena de detalle se convierte en ruido.
- Los de colores claros y separados (como el basilisco) salen bien.
- Pintar por partes a mano funciona (el minotauro), pero es lento y hay que conocer bien el modelo.

---

## 1. Dónde conseguir modelos

### A. Packs hechos ya en vóxeles (lo más parecido a lo que buscamos)

Están pensados para verse bien a tamaño pequeño, con paleta corta y silueta clara. No hay que convertir nada.

| Pack | Qué tiene | Licencia |
|---|---|---|
| [55 voxel creatures](https://opengameart.org/content/55-voxel-creatures) (OpenGameArt) | 55 criaturas y monstruos, con los archivos .vox | **CC0**: gratis, sin citar |
| [Voxel creature pack 1](https://opengameart.org/content/voxel-creature-pack1) (OpenGameArt) | 12 criaturas sencillas, hechas en MagicaVoxel | **CC0** |
| [Voxel models Fantasy Bundle](https://padadu.itch.io/voxel-models-fantasybundle) (padadu, itch.io) | Gólem, dragones y algo más; pocos modelos | **CC0** |
| [Fantasy Voxel Pack, personajes](https://vediagames.itch.io/characters-fantasy-voxel-pack) (vediagames) | Troll, capitán orco, cíclope, gólem…; incluye los archivos de MagicaVoxel | «Pon tu precio»; **mirar la licencia** |
| [Voxel Art](https://fuzzymanstudios.itch.io/voxel-art) (Fuzzy Man Studios) | 363 modelos (de todo, no solo criaturas) | Gratis, uso comercial; **mirar la licencia** |
| [Voxel Monsters](https://seyauni.itch.io/voxel-monsters) (seyauni) | Murciélago, avispa y conejo, con animaciones | Mirar la licencia |
| [Voxel Mythical Creatures](https://mrmgames.itch.io/voxel-mythical-creatures-pack) (mrmgames) | 10 criaturas animadas: centauro, cerbero, dragón, grifo, hidra, kraken, pegaso, fénix… | De pago (unos 30 $) |
| [Etiqueta «voxel» + «monsters»](https://itch.io/game-assets/tag-monsters/tag-voxel-rpg) en itch.io | Listado para seguir buscando | Varía |

### B. Modelos 3D de colores planos (para pasar por nuestro conversor)

Son de estilo «low poly», con un color por parte. Nuestro conversor los copia tal cual, sin adivinar nada.

| Pack | Qué tiene | Licencia |
|---|---|---|
| [Ultimate Monsters Pack](https://sketchfab.com/3d-models/ultimate-monsters-pack-fd72e114d119488da71fe3a16f216c4f) (Quaternius) | 50 monstruos animados | **CC0** |
| [KayKit Dungeon](https://kaylousberg.itch.io/kaykit-dungeon) y [Dungeon Remastered](https://kaylousberg.itch.io/kaykit-dungeon-remastered) (Kay Lousberg) | Personajes y más de 200 piezas de mazmorra | **CC0** |
| [DreamKit, monstruos](https://dreamerh.itch.io/dreamkit-character-pack-monsters) | Monstruos low poly | **CC0** |
| [Mazmorra modular low poly](https://quaternius.itch.io/lowpoly-modular-dungeon-pack) (Quaternius) | Más de 45 piezas de mazmorra | **CC0** |

### C. Generarlos con IA

- [Text2Vox](https://replicate.com/gfodor/text2vox) (Replicate): genera modelos **.vox de MagicaVoxel** a partir de un texto, con un ajuste de nivel de detalle.
- [VoxiGen](https://discourse.threejs.org/t/voxigen-ai-powered-browser-voxel-editor-generate-edit-3d-models-from-text-images/89926): editor de vóxeles en el navegador que genera modelos a partir de texto o de una imagen.
- [Hyper3D](https://hyper3d.ai/tools/voxel-3d-model-generator) y [3D AI Studio](https://3daistudio.com/blog/creating-3d-pixelized-models-a-quick-guide-to-voxel-modeling-with-3d-ai-studio): de pago, con estilo vóxel.
- Sirve para las criaturas que no encontremos en ningún pack, retocándolas luego a mano. Algún juego ya lo hace así: *Voxel Delvers* avisa de que usó IA para diseñar parte de sus modelos.

---

## 2. Técnicas

### Reglas para que una criatura pequeña se lea bien

1. **Silueta primero, detalle después.** Prueba recomendada: pintar el modelo entero de un solo color y mirarlo desde los 6 lados. Si se reconoce, la forma está bien. ([guía de vóxeles](https://openskillindex.com/skills/vibeforge1111-vibeship-spawner-skills-voxel-art))
2. **Tamaño orientativo:** entre 16 y 32 cubitos de alto para personajes muy pequeños; nosotros usamos 25. Con 16 de alto, la cabeza ocupa 4 o 5 y el cuerpo 5 o 6, es decir, cabeza grande (misma guía; tomar como punto de partida).
3. **Paleta corta:** entre 8 y 16 colores por figura; más de 16 suele ser demasiado. ([Divoom](https://divoom.com/blogs/setup-ideas/pixel-art-palette-how-many-colors), [Medium](https://alaingalvan.medium.com/pixel-art-design-for-game-dev-32d22c83a296))
4. **Cambio de tono en luces y sombras:** las luces tiran a amarillo o naranja y las sombras a azul o morado. El error típico es oscurecer sin cambiar el tono. ([GameDev.net](https://www.gamedev.net/articles/visual-arts/color-palettes-r4964/), [rampas de color](https://lpc.opengameart.org/node/20643))
5. **Contraste de claridad** entre partes, que importa más que el color. El contorno oscuro ayuda a leer la figura, y nosotros ya lo tenemos.
6. **Probar a la distancia real de la cámara**, no con zoom.
7. **Simetría:** modelar media figura en espejo y usar un ancho impar, para que haya una fila central. ([Sketchfab](https://sketchfab.com/blogs/community/art-spotlight-space-cows-mooon-landing/))
8. **Proporciones de criatura, no de humano:** un cuerpo humano con cabeza de animal no se cree. Hay que exagerar lo que la hace distinta. ([gamedev.net](https://gamedev.net/forums/topic/715354-i-could-need-some-feedback-on-a-voxel-character/5460790/))

### Cómo lo hacen otros juegos

- **Dead Cells: modelo 3D → pixel art.** Hacen un modelo 3D, lo dibujan a muy baja resolución con una paleta limitada y luego lo retocan. Así animan sin dibujar cada fotograma a mano. ([80.lv](https://80.lv/articles/case-study-dead-cells-character-art-pipeline), [Game Developer](https://gamedeveloper.com/program/gama-archive)) Hay herramientas que lo automatizan, como [Blender to Pixels](https://astropulse.itch.io/blender-to-pixels). **Nuestro motor ya hace algo parecido:** dibuja los vóxeles a baja resolución, con luz tramada y contorno.
- **«Pixel art en 3D» (t3ssel8r):** sombreado tipo cómic con pocos tonos y contornos de un píxel solo en los bordes salientes. El gran problema del estilo es que los píxeles «tiemblan» al mover la cámara. ([explicación de David Holland](https://davidholland.netlify.app/articles/3d-pixel-art-rendering), [artículo Texel Splatting](https://arxiv.org/html/2603.14587v1)) A nosotros no nos afecta, porque la cámara del combate está quieta.
- **Sprite stacking:** se apilan capas 2D, como cortes de un modelo de vóxeles, para fingir 3D. Lo usan *NIUM*, *CHUMBO.ZONE* y *Wee Boats*, y las capas se suelen hacer en MagicaVoxel. ([Creative Bloq](https://www.creativebloq.com/3d/video-game-design/this-technique-for-making-2d-pixel-art-look-3d-is-blowing-peoples-minds), [Wee Boats](https://itch.io/devlog/685630/using-sprite-stacking-for-pseudo-3d-in-wee-boats.amp), [guía](https://medium.com/@dev_dwarf/intermediate-guide-to-sprite-stacking-using-gamemaker-studio-2-26f1e9101371))
- **Estilos de vóxel:** un artista de vóxeles los clasifica en varios estilos (por ejemplo, «vector voxels» y «greeble voxels») en [Voxelart Styles in Video Games](https://maxparata.itch.io/monogon-dungeon/devlog/735581/voxelart-styles-in-video-games). Ahí sale *Tiberian Sun* como ejemplo clásico de unidades hechas con vóxeles.

### Juegos de referencia

- **Con vóxeles:** *Dungeon Voxel* (roguelike de mazmorras, en acceso anticipado), *Voxel Delvers* (mazmorras cooperativas), *Zoxel* (RPG), *Miner Rogue*. ([Steam: Dungeon Voxel](https://store.steampowered.com/app/1456560), [Voxel Delvers](https://store.steampowered.com/app/4123150)) Otros muy conocidos, que no he revisado en esta búsqueda: *Cube World*, *Crossy Road*, *Teardown*.
- **De dados y criaturas:** *Dicefolk*, un roguelike de dados que coleccionan criaturas míticas, con arte tradicional, no vóxel. ([PC Gamer](https://pcgamer.com/games/card-games/collect-a-stable-of-weird-monsters-and-dice-in-roguelike-dicefolk))
- **Listado general:** [MobyGames, juegos con gráficos de vóxeles](https://www.mobygames.com/game-group/visual-technique-style-voxel-graphics).

---

## 3. Herramientas

- **[MagicaVoxel](https://ephtracy.github.io/)**: el editor de vóxeles gratis que usa casi todo el mundo. Permite pintar y retocar modelos. Tutoriales: [Kodeco](https://www.kodeco.com/375-magicavoxel-3d-art-tutorial), [PremiumBeat](https://www.premiumbeat.com/blog/3d-voxel-art-magicavoxel) y un curso de [Domestika](https://www.domestika.org/en/courses/1404-introduction-to-voxel-art-for-character-design).
- **Conversores de modelo 3D a vóxeles:**
  - [Voxelity Pro](https://blendermarket.com/products/voxelity-pro-voxel-file-format-exchange), para Blender: convierte modelos con textura y exporta a .vox.
  - [mesh_to_vox](https://docs.rs/crate/mesh_to_vox/latest/source/src/main.rs) y [obj2voxel](https://github.com/cephdon/obj2voxel), de línea de comandos.
  - [Voxelizador GLB online](https://imagetostl.com/glb-to-voxel).
  - **Nuestro `tools/voxelize.py`**, que ya hace lo mismo y además agrupa colores.
- **Para importar .vox en Blender:** [complemento de MagicaVoxel](https://extensions.blender.org/add-ons/blender-magicavoxel/).

---

## 4. Lo que propongo para Mazmorra de Dados

1. **Que el juego lea archivos .vox directamente.** El formato de MagicaVoxel es sencillo y se puede leer en pocas líneas. Así podemos usar los packs del apartado 1A tal cual, y retocar en MagicaVoxel cualquier modelo (también los nuestros) y meterlo en el juego sin pasar por mí.
2. **Probar primero los packs CC0 de vóxeles:** [55 voxel creatures](https://opengameart.org/content/55-voxel-creatures) y [Voxel creature pack 1](https://opengameart.org/content/voxel-creature-pack1). Ya están hechos a mano a un tamaño parecido al nuestro, con paleta corta. Es lo que más probabilidades tiene de daros el estilo que buscáis.
3. **Para lo que falte, Quaternius (CC0, colores planos)** por nuestro conversor. Y para criaturas muy concretas, **Text2Vox** con IA, retocando luego en MagicaVoxel.
4. **Una guía de estilo propia**, aplicada a todo lo que entre: paleta común para el juego (más o menos 32 colores, con cambio de tono), 25 cubitos de alto, cabeza grande y ojos o detalles brillantes como puntos de atención.
5. Si queréis pintar vosotros, **MagicaVoxel en el ordenador** sustituye al «pincel del laboratorio» que propuse: es mejor y gratis.

Para descargar los packs desde aquí haría falta permitir esas webs en el entorno (opengameart.org, y los de itch.io). O me los podéis pasar como habéis hecho con los .glb.
