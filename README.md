# FCC delega

Plugin per Claude Code: delega a **Free Claude Code** (modelli gratuiti NVIDIA, tra cui Nemotron 3 Ultra, o GPT) i compiti meccanici su file locali, per risparmiare token Claude. Genera anche immagini gratis con FLUX (NVIDIA).

## Cosa contiene
- **Skill `fcc-delega`**: quando e come delegare, ordine dei modelli (FCC → Haiku → Sonnet; Opus pianifica e controlla), verifica finale.
- **Skill `flux-immagini`**: per ogni immagine si parte da FLUX 3 Klein (gratis via NVIDIA); i generatori a crediti solo se FLUX non basta, dopo il preventivo.
- **Strumenti MCP** `fcc_delega` e `genera_immagine`.
- **Script** `bin/fcc-delega` e `bin/fcc-immagine`, con protezioni: niente lavoro su home/Documents/Desktop/Downloads interi, nessun file cancellato, log in `~/.fcc/logs/`.

## Requisiti
- macOS con **Free Claude Code** (pacchetto PyPI `free-claude-code`), installato con:
  ```
  uv tool install free-claude-code
  ```
  Poi configuralo dalla sua app/Admin con la tua chiave NVIDIA NIM (gratuita su build.nvidia.com). Deve rispondere su `127.0.0.1:8082` e fornire il comando `fcc-claude`.
- `uv` per il connettore MCP.
- Per le immagini: chiave NVIDIA in `~/.fcc/image.env` → `NVIDIA_IMAGE_API_KEY=...` (mai nel repository).

## Installazione
```
/plugin marketplace add Ads-1986/fcc-delega
/plugin install fcc-delega@fcc-delega
```

## Uso
```
fcc-delega <cartella> "<compito>" [modello]
```
`modello`: vuoto = default FCC; `ultra` = Nemotron 3 Ultra 550B; oppure un id FCC (`curl -s http://127.0.0.1:8082/v1/models`).
