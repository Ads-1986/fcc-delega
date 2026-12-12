"""Connettore MCP: delega compiti meccanici su file a Free Claude Code (FCC) e genera immagini gratis.

Espone gli strumenti `fcc_delega` e `genera_immagine`, che eseguono gli script nella cartella bin/
del plugin (o, se mancano, quelli in ~/.local/bin).
"""
import os
import subprocess
from pathlib import Path

from mcp.server.fastmcp import FastMCP

HOME = Path.home()
BIN = Path(__file__).resolve().parent.parent / "bin"
BLOCKED = {HOME, Path("/"), HOME / "Documents", HOME / "Desktop", HOME / "Downloads"}


def _script(name: str) -> Path:
    p = BIN / name
    return p if p.exists() else HOME / ".local" / "bin" / name


mcp = FastMCP("fcc-delega")


@mcp.tool()
def fcc_delega(cartella: str, compito: str, modello: str = "") -> str:
    """Delega a Free Claude Code (modelli gratuiti NVIDIA o GPT) un compito MECCANICO e voluminoso
    su file locali del Mac: rinomine, conversioni, smistamento in cartelle, estrazione dati da molti
    file in una tabella, generazione di file in serie da un template già approvato.
    NON usare per lavoro creativo, testi di brand, design, Figma o immagini.

    cartella: percorso assoluto di una sottocartella di progetto (es. /Users/.../Documents/Progetto/foto).
    compito: istruzioni precise e autosufficienti (input, output atteso, convenzioni di nome).
    modello: opzionale, id FCC (es. openai/gpt-6.2-sol per compiti più impegnativi) oppure "ultra" = Nemotron 3 Ultra 550B (gratuito, ragionamento pesante, contesto 1M, più lento); vuoto = default gratuito.
    Restituisce il riepilogo dell'esecuzione: verificalo prima di riferire all'utente.
    """
    p = Path(os.path.expanduser(cartella)).resolve()
    if not p.is_dir():
        return f"Cartella non trovata: {p}"
    if p in BLOCKED or HOME not in p.parents:
        return f"Rifiutato: {p} non è una sottocartella di progetto nella home."
    args = ["/bin/zsh", str(_script("fcc-delega")), str(p), compito] + ([modello] if modello else [])
    env = dict(os.environ, PATH=f"{HOME}/.local/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin")
    try:
        r = subprocess.run(args, capture_output=True, text=True, timeout=1200, env=env)
    except subprocess.TimeoutExpired:
        return "Tempo scaduto (20 min). Controlla il log in ~/.fcc/logs/delega-*.log."
    out = (r.stdout + r.stderr).strip()
    return out[-6000:] if out else f"Nessun output (exit {r.returncode})."


@mcp.tool()
def genera_immagine(cartella: str, prompt: str, formato: str = "quadrato", nome: str = "") -> str:
    """Genera un'immagine GRATIS con FLUX 3 Klein (NVIDIA) e la salva come .jpg in una cartella del Mac.
    Usala per immagini di post, mood, foto editoriali e illustrazioni, al posto dei generatori a crediti
    quando basta una buona qualità.

    cartella: percorso assoluto di una sottocartella di progetto (viene creata se manca).
    prompt: in INGLESE, descrittivo (soggetto, ambiente, luce, stile, colori del brand). Con persone, includi
      sempre persone di più etnie. FLUX scrive male i testi: non chiedere scritte nell'immagine, il titolo
      si aggiunge dopo (es. in Figma).
    formato: quadrato (1024x1024) | post (4:5, 896x1120) | story (9:16) | orizzontale (16:9).
    nome: nome del file senza estensione (opzionale).
    Restituisce il percorso del file: aprilo e controllalo prima di proporlo all'utente.
    """
    p = Path(os.path.expanduser(cartella)).resolve()
    if p in BLOCKED or HOME not in p.parents:
        return f"Rifiutato: {p} non è una sottocartella di progetto nella home."
    try:
        r = subprocess.run(["/usr/bin/python3", str(_script("fcc-immagine")), str(p), prompt, formato, nome],
                           capture_output=True, text=True, timeout=300)
    except subprocess.TimeoutExpired:
        return "Tempo scaduto (5 min): il servizio NVIDIA è lento, riprova più tardi."
    return (r.stdout + r.stderr).strip() or f"Nessun output (exit {r.returncode})."


if __name__ == "__main__":
    mcp.run()
