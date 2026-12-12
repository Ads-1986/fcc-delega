---
name: flux-immagini
description: Genera immagini GRATIS con FLUX (FLUX 3 Klein, fallback FLUX.1 schnell, via NVIDIA) per post, mood, foto editoriali e illustrazioni, prima di usare qualsiasi generatore a crediti. Usala ogni volta che serve un'immagine e basta una buona qualità senza testo nell'immagine.
---

# Immagini gratis con FLUX

Regola: per ogni immagine si parte da FLUX (gratis). I generatori a crediti si usano solo se FLUX non basta, e solo dopo aver indicato il costo stimato e avuto l'ok.

## Quando
- SÌ: immagini per post, mood board, foto editoriali, illustrazioni, sfondi, varianti di concept.
- NO (passa a un generatore a crediti, con preventivo): testo leggibile dentro l'immagine, editing di una foto esistente, qualità massima per stampa o campagne, video.

## Come
1. Scrivi il prompt in **inglese**, descrittivo: soggetto, ambiente, luce, inquadratura, stile, colori del brand.
   - Con persone: includi sempre persone di più etnie.
   - Nessuna scritta nell'immagine: FLUX scrive male, il titolo si aggiunge dopo (es. in Figma).
2. Scegli il formato: `quadrato` (1024x1024), `post` (4:5, 896x1120), `story` (9:16), `orizzontale` (16:9).
3. Genera con lo strumento MCP `genera_immagine` (cartella, prompt, formato, nome) oppure da Bash:
   ```
   "${CLAUDE_PLUGIN_ROOT}/bin/fcc-immagine" "<cartella di progetto>" "<prompt>" [formato] [nome]
   ```
   Il file viene salvato come .jpg nella cartella (creata se manca); mai in home, Documents, Desktop o Downloads interi.
4. **Apri e controlla** l'immagine prima di proporla. Se non va, correggi il prompt e rigenera (è gratis); dopo 2-3 tentativi falliti proponi un generatore a crediti con il costo stimato.
5. Riferisci: percorso del file, modello usato (FLUX 3 Klein o schnell), costo 0 USD.

## Requisiti
- Chiave NVIDIA in `~/.fcc/image.env` (`NVIDIA_IMAGE_API_KEY=...`), mai nel repository né nella chat.
- Limite di FLUX 3 Klein: circa 1 megapixel per immagine.
