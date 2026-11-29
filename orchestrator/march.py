#!/usr/bin/env python3
"""March: mini orchestratore locale (Ollama). Modifica UN file per volta."""
import argparse, difflib, json, pathlib, subprocess, sys, urllib.error, urllib.request

OLLAMA = "http://localhost:11434/api/chat"
REGOLE_DEFAULT = pathlib.Path(__file__).resolve().parent / "regole-march.md"
SCHEMA = {
    "type": "object",
    "properties": {
        "spiegazione": {"type": "string"},
        "nuovo_contenuto": {"type": "string"},
    },
    "required": ["spiegazione", "nuovo_contenuto"],
}


def chiedi(model, messaggi):
    body = {"model": model, "messages": messaggi, "stream": False,
            "think": False, "format": SCHEMA, "options": {"temperature": 0.2}}
    req = urllib.request.Request(OLLAMA, json.dumps(body).encode(),
                                 {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=600) as r:
        return json.loads(json.loads(r.read())["message"]["content"])


def lavora(model, regole, path, richiesta, test):
    vecchio = path.read_text()
    system = ("Sei March, assistente di programmazione. Rispondi in italiano.\n"
              + regole + "\nRestituisci SEMPRE il file completo modificato, "
              "cambiando solo quello che serve alla richiesta.")
    messaggi = [
        {"role": "system", "content": system},
        {"role": "user", "content": "File %s:\n%s\n\nRichiesta: %s" % (path, vecchio, richiesta)},
    ]
    for tentativo in range(1, 4):
        try:
            out = chiedi(model, messaggi)
        except urllib.error.URLError:
            print("Ollama non risponde. Avvialo con: brew services start ollama")
            return
        except (KeyError, json.JSONDecodeError) as e:
            print("Risposta del modello in formato sbagliato (%s). Riprova." % e)
            return
        nuovo = out["nuovo_contenuto"]
        print("\n[March] " + out["spiegazione"] + "\n")
        diff = difflib.unified_diff(vecchio.splitlines(), nuovo.splitlines(),
                                    "prima", "dopo", lineterm="")
        print("\n".join(diff) or "(nessuna differenza)")
        if input("\nApplico? [Y/N] ").strip().lower() != "y":
            print("Annullato, nessun file modificato.")
            return
        path.write_text(nuovo if nuovo.endswith("\n") else nuovo + "\n")
        if not test:
            return
        r = subprocess.run(test, shell=True, capture_output=True, text=True)
        esito = (r.stdout + r.stderr).strip()
        print(esito)
        if r.returncode == 0:
            print("\n[March] Test superati.")
            return
        print("\n[March] Test falliti (tentativo %d/3), riprovo..." % tentativo)
        vecchio = nuovo
        messaggi += [
            {"role": "assistant", "content": json.dumps(out)},
            {"role": "user", "content": "I test falliscono:\n%s\nCorreggi il file." % esito},
        ]
    print("Dopo 3 tentativi i test falliscono ancora: controlla a mano.")


def main():
    ap = argparse.ArgumentParser(description="March: assistente locale per modificare file di codice.")
    ap.add_argument("file", nargs="?")
    ap.add_argument("richiesta", nargs="?")
    ap.add_argument("--test", help="comando di test da lanciare dopo la modifica")
    ap.add_argument("--model", default="qwen3-16k")
    ap.add_argument("--rules", default=str(REGOLE_DEFAULT))
    a = ap.parse_args()

    regole_path = pathlib.Path(a.rules).expanduser()
    regole = regole_path.read_text() if regole_path.exists() else ""

    if a.file and a.richiesta:  # modalita' singola
        lavora(a.model, regole, pathlib.Path(a.file).expanduser(), a.richiesta, a.test)
        return

    # modalita' interattiva
    print("March (modello %s). Invio a vuoto per uscire." % a.model)
    ultimo_test = a.test or ""
    try:
        while True:
            f = input("\nFile: ").strip()
            if not f:
                break
            p = pathlib.Path(f).expanduser()
            if not p.is_file():
                print("File non trovato: %s (sei nella cartella giusta?)" % p)
                continue
            r = input("Cosa vuoi fare? ").strip()
            if not r:
                continue
            t = input("Comando di test [%s]: " % (ultimo_test or "nessuno")).strip()
            if t == "-":
                ultimo_test = ""
            elif t:
                ultimo_test = t
            lavora(a.model, regole, p, r, ultimo_test or None)
    except (KeyboardInterrupt, EOFError):
        pass
    print("\nA presto!")


if __name__ == "__main__":
    main()
