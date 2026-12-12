---
name: fcc-delega
description: Delega a Free Claude Code (FCC, modelli gratuiti NVIDIA come Nemotron e Nemotron 3 Ultra, o GPT) i compiti meccanici e ripetitivi su file locali (rinomine, conversioni, smistamento cartelle, estrazione dati da molti file, file in serie da un modello già deciso) e le analisi lunghe su file locali, per risparmiare token Claude. Genera anche immagini gratis con FLUX. Usala quando il compito è voluminoso ma chiaro e non richiede qualità creativa.
---

# Delegare a FCC

Ruoli: Claude (questa sessione) **pianifica e controlla**; FCC **esegue** il lavoro meccanico.

Ordine per risparmiare token Claude: prima FCC se il compito riguarda file locali ed è meccanico, poi Haiku, poi Sonnet; Opus solo per pianificare, decidere e controllare.

## Quando delegare
- SÌ: rinominare/smistare/convertire molti file, estrarre dati da tanti PDF/CSV in una tabella, creare file in serie da un template già approvato, controlli di formato ripetitivi.
- SÌ con `ultra`: documenti molto lunghi, molti file da confrontare, ragionamenti a più passaggi su materiale locale, prima stesura di sintesi da verificare.
- NO: strategia, copy di brand, design, Figma, video, decisioni, qualsiasi cosa dove conta la qualità → resta in Claude.
- NO: compiti brevi (meno di ~5 file o una sola modifica): fallo direttamente.

## Come
1. Definisci il compito in modo preciso e autosufficiente: cartella, input, output atteso, convenzioni di nome, cosa NON fare.
2. Lancia lo strumento MCP `fcc_delega` (cartella, compito, modello) oppure, da Bash:
   ```
   "${CLAUDE_PLUGIN_ROOT}/bin/fcc-delega" "<cartella di progetto>" "<compito>" [modello]
   ```
   - Modello di default: quello impostato nell'Admin FCC (Nemotron NVIDIA, gratuito).
   - `ultra` = Nemotron 3 Ultra 550B (gratuito, contesto 1M, più lento).
   - Altri id: `anthropic/nvidia_nim/moonshotai/kimi-k3.1-pro`, `anthropic/nvidia_nim/mistralai/mistral-large-4-1t-a52b`, `openai/gpt-6.2-sol` (consuma l'abbonamento ChatGPT). Elenco: `curl -s http://127.0.0.1:8082/v1/models`.
   - Mai su home, Documents, Desktop o Downloads interi: lo script rifiuta.
   - Timeout lungo (fino a 10 min); per lavori più lunghi in background, poi leggi il log.
3. **Controlla** il risultato: leggi il riepilogo e verifica a campione i file. Se qualcosa non va, correggi o rilancia con istruzioni più precise.
4. Riferisci all'utente in breve: cosa è stato delegato e a quale modello, esito, log (`~/.fcc/logs/delega-*.log`).

## Immagini gratis
Per qualsiasi immagine usa la skill `flux-immagini` (FLUX via NVIDIA, gratis) prima dei generatori a crediti.

## Limiti
- Serve Free Claude Code installato e acceso sulla porta 8082 (lo script prova ad avviarlo).
- Le immagini richiedono una chiave NVIDIA in `~/.fcc/image.env` (`NVIDIA_IMAGE_API_KEY=...`).
- I modelli FCC sono meno affidabili di Claude: sempre una verifica finale.
- Lo script non cancella file: gli scarti vanno in `_scarti`.
