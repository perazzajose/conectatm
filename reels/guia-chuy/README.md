# Reel "¿Venís al Chuy?" (guia-chuy)

Video vertical de 21,6 s con el estilo propio de la Guía del Chuy (asfalto, carteles verdes de ruta, doble línea amarilla, Barlow Condensed). Hecho el 16/12/2026 para la página de Facebook, pensado para la temporada de verano.

1. **Gancho (0–2,6 s):** "¿Venís al Chuy? Una ciudad, dos países", con la avenida partida por la doble amarilla: Uruguay (Avenida Brasil) y Brasil (Avenida Uruguai).
2. **Demo (2,6–10,8 s):** grabación real de `/chuy` (acelerada x1,8): portada, índice, migraciones, monedas y "¿Dónde ir?".
3. **Resultado (10,8–17,6 s):** cuatro carteles con datos de `src/data/chuy.js` (revisado en noviembre de 2026) y un mojón que pasa de km 0 a km 10 al llegar a la Barra del Chuy.
4. **Cierre (17,6–21,6 s):** "Guía gratis · Chuy · Chuí", `conectatumundo.net/chuy`, WhatsApp para comercios y aviso de confirmar antes de viajar.

Recursos con motivo: la doble amarilla (la avenida es la frontera), los carteles verdes de ruta (el estilo de la guía) y el mojón de km (la guía da las distancias así). Los carriles corren todo el video: se avanza por la avenida.

- `captura/guion.json`: guion de la demo.
- `assets/musica/generar.py`: **música incluida**, tema propio (96 bpm, groove de verano con acordes a contratiempo y marimba), a volumen 0,25. El MP4 final se normaliza a −16 LUFS con ffmpeg.

Avisos aceptados: `container_overflow` en los carteles que entran desde fuera de cuadro y `contrast_aa_failure` en las líneas de carril.
