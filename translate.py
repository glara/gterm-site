#!/usr/bin/env python3
"""Write the Spanish page from index.html: python3 translate.py [output directory].

index.html is the only page to edit. If a text here is no longer in it, this fails, so the Spanish page cannot go stale
unnoticed. Text that shows the app's own interface stays in English, like the app.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).parent

SPANISH = {
    # Document
    '<html lang="en">': '<html lang="es">',
    "gTerm — a native macOS terminal": "gTerm: una terminal nativa para macOS",
    "A native macOS terminal that draws markdown, keeps your SSH hosts, and shows what every tab is running.": "Una terminal nativa para macOS que dibuja markdown, guarda tus servidores SSH y muestra qué corre en cada pestaña.",
    'href="icon.png"': 'href="../icon.png"',
    'src="icon.png"': 'src="../icon.png"',
    'fetch("price.json"': 'fetch("../price.json"',
    '<a href="es/index.html" hreflang="es" lang="es">Español</a>': '<a href="../index.html" hreflang="en" lang="en">English</a>',
    # Navigation
    '<a href="#tabs" class="hidesm">Tabs</a>': '<a href="#tabs" class="hidesm">Pestañas</a>',
    '<a href="#safety" class="hidesm">Locks</a>': '<a href="#safety" class="hidesm">Bloqueo</a>',
    'href="#get">Buy</a>': 'href="#get">Comprar</a>',
    "Download for macOS": "Descargar para macOS",
    "Download gTerm for macOS": "Descargar gTerm para macOS",
    # Hero
    "The terminal that reads markdown.": "La terminal que lee markdown.",
    "Print a README, release notes or an AI’s answer. gTerm draws the headings, tables and code right in the output.": "Imprime un README, unas notas de versión o la respuesta de una IA. gTerm dibuja los títulos, las tablas y el código ahí mismo.",
    "Show the source": "Ver el original",
    "Draw it": "Dibujarlo",
    "A server is a tab.": "Un servidor es una pestaña.",
    "Pick a saved host and it opens here, with its own icon and address. If the connection fails, the pane stays open so you can read why.": "Elige un servidor guardado y se abre aquí, con su ícono y su dirección. Si la conexión falla, el panel queda abierto para que leas por qué.",
    "See the cost of every pane.": "Mira cuánto consume cada panel.",
    "CPU and memory cover the shell and everything it started. Lock the pane, top right, and ⌘W leaves it alone.": "La CPU y la memoria incluyen el shell y todo lo que inició. Bloquea el panel, arriba a la derecha, y ⌘W no lo toca.",
    "Example tabs": "Pestañas de ejemplo",
    "Change pane color": "Cambiar el color del panel",
    "Lock pane": "Bloquear panel",
    "Unlock pane": "Desbloquear panel",
    # SSH
    "Your servers, already in there.": "Tus servidores, ya adentro.",
    "Import ~/.ssh/config and your hosts become a searchable list, with groups, favorites and a history of every connection.": "Importa ~/.ssh/config y tendrás tus servidores en una lista con búsqueda, grupos, favoritos y un historial de conexiones.",
    "Keys can stay in 1Password: turn on its SSH agent per host. gTerm runs the ssh that ships with macOS, so your config still applies.": "Tus llaves pueden quedarse en 1Password: activa su agente SSH en cada servidor. gTerm usa el ssh que trae macOS, así que tu configuración sigue valiendo.",
    "all your hosts": "todos tus servidores",
    "connect to user@host": "conectar a usuario@servidor",
    "2 minutes ago": "hace 2 minutos",
    "yesterday": "ayer",
    "3 days ago": "hace 3 días",
    "last month": "el mes pasado",
    # Tabs
    "Tabs that tell you what’s running.": "Pestañas que dicen qué está corriendo.",
    "Each tab shows its folder, the program in front and what it’s using. The icon follows: an editor, a server, a Node or Swift project.": "Cada pestaña muestra su carpeta, el programa activo y cuánto consume. El ícono cambia con ella: un editor, un servidor, un proyecto de Node o de Swift.",
    "Prefer them small? Switch to one-line tabs in Settings.": "¿Las prefieres pequeñas? En los ajustes puedes pasarlas a una sola línea.",
    # Locks
    "Nothing closes by accident.": "Nada se cierra por accidente.",
    "Close a pane while something runs and gTerm names it and asks first. Lock a pane and ⌘W skips it. If a locked shell exits, the pane waits for you with a Restart button.": "Si cierras un panel con algo en marcha, gTerm te dice qué es y pregunta antes. Si lo bloqueas, ⌘W no lo cierra. Y si su shell termina, el panel te espera con un botón para reiniciarlo.",
    # Closing
    "Also in the box:": "También incluye:",
    "split panes, a command palette, five themes plus your own colors, plugins written as one JSON file, and automatic updates.": "paneles divididos, paleta de comandos, cinco temas además de tus propios colores, plugins que son un solo archivo JSON y actualizaciones automáticas.",
    "Buy gTerm": "Comprar gTerm",
    "Runs on macOS 15 and later, on Apple Silicon. A license key from checkout unlocks the app.": "Funciona en macOS 15 o posterior, con Apple Silicon. Al comprar recibes una clave de licencia que activa la app.",
    # Price
    'const LOCALE = "en-US";': 'const LOCALE = "es-419";',
    '{ month: "month", year: "year", once: "one-time" }': '{ month: "mes", year: "año", once: "pago único" }',
}


def translate(page: str) -> str:
    # Longest first, so a short text never breaks a longer one that contains it.
    for english in sorted(SPANISH, key=len, reverse=True):
        if english not in page:
            sys.exit(f"translate.py: not found in index.html: {english}")

        page = page.replace(english, SPANISH[english])

    return page


def main() -> None:
    output = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT
    target = output / "es" / "index.html"
    page = translate((ROOT / "index.html").read_text(encoding="utf-8"))

    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(page, encoding="utf-8")


if __name__ == "__main__":
    main()
