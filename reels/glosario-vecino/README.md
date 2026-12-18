# Reel "¿Te hablan en chino?" (glosario-vecino)

Video vertical de 21,6 s, estilo marca azul. Hecho el 18/12/2026 para la página de Facebook, pensado para comercios.

1. **Gancho (0–2,6 s):** "¿Te hablan en chino?" con las palabras técnicas del glosario (DOMINIO, SEO, POS, LA NUBE, WMS…) y abajo una ya traducida (SEO).
2. **Demo (2,6–10,2 s):** grabación real de la sección "¿Qué significa eso?" de `/aprende` (acelerada x1,2). Las píldoras de arriba se encienden cuando la página abre cada explicación.
3. **Resultado (10,2–17,4 s):** tres tarjetas salen de sus píldoras y se dan vuelta: del término a la frase simple, con los textos de `src/pages/aprende/Glosario.jsx`.
4. **Cierre (17,4–21,6 s):** "¿Otra palabra rara? Preguntame y te la explico", WhatsApp, `conectatumundo.net/aprende` y logo.

Recursos con motivo: las píldoras que se encienden (el acordeón de la página abre cada palabra), las tarjetas que se dan vuelta (el glosario traduce) y las píldoras que pasan de escena a escena hasta el cierre.

- `captura/guion.json`: guion de la demo (`REEL_PLAYWRIGHT=<playwright global> npm run reel -- reels/glosario-vecino/captura/guion.json --web http://localhost:5173`, después recortar con ffmpeg: `-ss 0.8 -t 8.8 -vf "setpts=PTS/1.2,crop=1080:1300:0:0,scale=1000:1204"`).
- `assets/musica/generar.py`: **música incluida**, tema propio (108 bpm, pizzicato y campanitas), a volumen 0,25.

MP4: `HYPERFRAMES_BROWSER_PATH=/usr/bin/google-chrome npx --yes hyperframes@0.9.23 render --output renders/glosario-vecino-raw.mp4` y normalizar:
`ffmpeg -i renders/glosario-vecino-raw.mp4 -c:v copy -af "loudnorm=I=-16:TP=-1.5:LRA=11" -ar 48000 -c:a aac -b:a 192k renders/glosario-vecino.mp4`

Avisos aceptados: `content_overlap`/`contrast_aa_failure` en las caras ocultas de las tarjetas que se dan vuelta, `container_overflow` en los brillos y `line_unread` en LA NUBE del resultado (ya se leyó en la demo).
