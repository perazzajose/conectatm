# Reel "CV de frontera" (cv-frontera)

Video vertical de 22,9 s, estilo Canva morado y **bilingüe español / portugués** para llegar a los dos lados de la frontera (Chuy · Chuí). Hecho el 14/12/2026.

1. **Gancho (0–2,4 s):** "¿Buscás trabajo? / Procurando emprego?" con el CV terminado ya visible.
2. **Demo (2,4–12,4 s):** grabación real del generador (`/laboral/cv`, modo paso a paso), acelerada x3,2 y marcada "x3". El título y el contador "PASO N DE 6" siguen los pasos reales de la grabación.
3. **Resultado (12,4–19,2 s):** el PDF real que descarga el generador. Después, tres beneficios: Gratis, Desde el celular, CV en español.
4. **Cierre (19,2–22,8 s):** "Comentá «CV» / Comente «CV»" y te paso el link, `conectatumundo.net/laboral/cv`, logo y WhatsApp.

Recursos con motivo: el contador de pasos con barra de progreso (el generador va de a un paso), los títulos dobles español/portugués (la frontera) y la hoja que sale del celular (el PDF que descarga el botón).

- `captura/guion.json`: guion para grabar la demo (`REEL_PLAYWRIGHT=<playwright global> npm run reel -- reels/cv-frontera/captura/guion.json --web http://localhost:5173`).
- `captura/sacar-pdf.mjs`: completa el CV y descarga el PDF real (después `pdftoppm -r 220 -png -f 1 -l 1`).
- `assets/musica/`: **música incluida**, tema propio con aire de bossa generado por código (`generar.py`, 100 bpm, sin derechos de terceros). Va a volumen 0,25 debajo de los efectos.

MP4: `HYPERFRAMES_BROWSER_PATH=/usr/bin/google-chrome npx --yes hyperframes@0.9.23 render --output renders/cv-frontera-raw.mp4` y normalizar:
`ffmpeg -i renders/cv-frontera-raw.mp4 -c:v copy -af "loudnorm=I=-16:TP=-1.5:LRA=11" -c:a aac -b:a 192k renders/cv-frontera.mp4`

Avisos aceptados: `contrast_aa_failure` en las cintas (el detector toma el fondo morado en lugar de la cinta lila).
