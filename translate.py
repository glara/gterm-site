#!/usr/bin/env python3
"""Write the Spanish page from index.html: python3 translate.py [output directory].

index.html is the only page to edit. If a text here is no longer in it, this fails, so the Spanish page cannot go stale
unnoticed. Text that shows the app's own interface stays in English, like the app.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).parent

SPANISH = {
    "gTerm: the Mac terminal for working with agents": "gTerm: la terminal para Mac hecha para trabajar con agentes",
    "A terminal for Mac that tells you when an AI agent needs you, draws its markdown and diagrams, and keeps your SSH servers.": "Una terminal para Mac que te avisa cuando un agente de IA te necesita, dibuja su markdown y sus diagramas, y guarda tus servidores SSH.",
    "Go do something else.<br>gTerm calls you.": "Haz otra cosa.<br>gTerm te avisa.",
    "While an agent works you can see it from anywhere on your Mac, even with gTerm hidden. It works with any agent that reports its status.": "Mientras un agente trabaja, lo ves desde cualquier parte de tu Mac, incluso con gTerm oculta. Funciona con cualquier agente que informe su estado.",
    "<b>In the Dock.</b> A light runs around the icon while there is work going on.": "<b>En el Dock.</b> Una luz recorre el ícono mientras hay trabajo en curso.",
    "Two agents working": "Dos agentes trabajando",
    "One needs you": "Uno te necesita",
    "One has finished": "Uno terminó",
    "<b>In the menu bar.</b> Click it for the full list and jump to any of them.": "<b>En la barra de menús.</b> Haz clic para ver la lista completa e ir a cualquiera.",
    "<b>Fix the login</b>": "<b>Arreglar el login</b>",
    "<b>Renew certificates</b>": "<b>Renovar certificados</b>",
    "<b>On each tab.</b> Its task, its folder, how long it has been, and the CPU and memory it uses.": "<b>En cada pestaña.</b> Su tarea, su carpeta, cuánto lleva y la CPU y memoria que usa.",
    "<b>In a notification.</b> Click it and you are in the right pane.": "<b>En una notificación.</b> Haz clic y llegas al panel correcto.",
    "<b>What is left of your Claude plan.</b> The menu bar list shows your session and your week, and warns you if the session will run out before it resets. It takes one line in Claude Code's settings.": "<b>Cuánto te queda de tu plan de Claude.</b> La lista de la barra de menús muestra tu sesión y tu semana, y te avisa si la sesión se va a acabar antes de renovarse. Requiere una línea en la configuración de Claude Code.",
    "Ask for a diagram and see it": "Pide un diagrama y míralo ahí mismo",
    "When an agent answers with a Mermaid flowchart, gTerm draws it right there, in your theme's colors. Click it to zoom, follow the connections of each step, and save it as an image or PDF.": "Cuando un agente responde con un diagrama de flujo en Mermaid, gTerm lo dibuja en la misma salida, con los colores de tu tema. Haz clic para acercarlo, seguir las conexiones de cada paso y guardarlo como imagen o PDF.",
    "A checkout flowchart drawn by gTerm in the middle of an answer": "Un diagrama de flujo de una compra, dibujado por gTerm en medio de una respuesta",
    'href="#diagrams">Diagrams</a>': 'href="#diagrams">Diagramas</a>',
    "Read the answer, not the symbols": "Lee la respuesta, no los símbolos",
    "Agents write in markdown, and most terminals show it raw. gTerm draws the headings, tables and checklists right in the output. Drag the line to compare, in any of its six themes.": "Los agentes escriben en markdown y la mayoría de las terminales lo muestra en bruto. gTerm dibuja los títulos, las tablas y las listas en la misma salida. Arrastra la línea para comparar, en cualquiera de sus seis temas.",
    "Release notes drawn by gTerm": "Notas de versión dibujadas por gTerm",
    "The same release notes as plain markdown": "Las mismas notas como markdown sin dibujar",
    "How much of the text is drawn": "Cuánto del texto está dibujado",
    ">In gTerm<": ">En gTerm<",
    "Without drawing": "Sin dibujar",
    "Your servers, one click away": "Tus servidores, a un clic",
    "Import your ~/.ssh/config and stop remembering addresses. Search, group and mark favorites. Your keys can stay in 1Password.": "Importa tu ~/.ssh/config y deja de recordar direcciones. Busca, agrupa y marca favoritos. Tus llaves pueden quedarse en 1Password.",
    "The SSH window with five servers, their groups and when each was last used": "La ventana SSH con cinco servidores, sus grupos y cuándo se usó cada uno",
    "Everything in one window": "Todo en una ventana",
    "Split a tab into panes and give each one a color. Lock the one with your dev server and ⌘W skips it. If something is still running, gTerm asks before closing.": "Divide una pestaña en paneles y dale un color a cada uno. Bloquea el de tu servidor de desarrollo y ⌘W no lo toca. Si algo sigue corriendo, gTerm pregunta antes de cerrar.",
    "Three panes: a locked dev server in green, finished tests in blue and an agent asking a question in orange": "Tres paneles: un servidor de desarrollo bloqueado en verde, pruebas terminadas en azul y un agente que pregunta en naranja",
    "Hands on the keyboard": "Sin soltar el teclado",
    "And when you reopen gTerm, your windows, tabs and their recent output are back.": "Y al reabrir gTerm, vuelven tus ventanas, tus pestañas y su salida reciente.",
    "Copy everything the last command printed": "Copiar todo lo que mostró el último comando",
    "Jump to the previous command": "Saltar al comando anterior",
    "Search every action by name": "Buscar cualquier acción por su nombre",
    "Connect to a server": "Conectar a un servidor",
    "Split the pane": "Dividir el panel",
    "Show markdown drawn or as written": "Ver el markdown dibujado o como se escribió",
    "Get gTerm": "Consigue gTerm",
    "Buy a license, download the app and paste the key that arrives by email. It works on up to three Macs.": "Compra una licencia, descarga la app y pega la clave que llega por correo. Sirve en hasta tres Mac.",
    "Buy a license": "Comprar licencia",
    "Download for macOS": "Descargar para macOS",
    "data-download>Download</a>": "data-download>Descargar</a>",
    "Can I use it without a license?": "¿Puedo usarla sin licencia?",
    "No. You can download it, but it needs a key to open a terminal.": "No. Puedes descargarla, pero necesita una clave para abrir una terminal.",
    "Will my Mac run it?": "¿Funciona en mi Mac?",
    "Yes, if it has an Apple chip (M1 or later) and macOS 15 or later.": "Sí, si tiene un chip de Apple (M1 o posterior) y macOS 15 o posterior.",
    "Which agents does it work with?": "¿Con qué agentes funciona?",
    "Any that runs in a terminal. The live status shows for Claude Code and for programs that report theirs. Those that only send notifications show the notice.": "Con cualquiera que corra en una terminal. El estado en vivo se ve con Claude Code y con los programas que informan el suyo. De los que solo envían notificaciones, ves el aviso.",
    "Do I have to change my setup?": "¿Tengo que cambiar mi configuración?",
    "No. gTerm opens your usual shell with your own configuration. Jumping between commands and copying their output need zsh, the shell that macOS uses by default.": "No. gTerm abre tu shell de siempre con tu configuración. Saltar entre comandos y copiar su salida requiere zsh, el que macOS usa por defecto.",
    "Does it work offline?": "¿Funciona sin internet?",
    "Yes. It checks the license online and keeps working for up to four days without a connection.": "Sí. Verifica la licencia en línea y sigue funcionando hasta cuatro días sin conexión.",
    'aria-label="Enlarged screenshot"': 'aria-label="Captura ampliada"',
    'aria-label="Close"': 'aria-label="Cerrar"',
    'const ZOOM_LABEL = "View larger";': 'const ZOOM_LABEL = "Ver más grande";',
    "Back to top": "Volver arriba",
    'href="#agents">Agents</a>': 'href="#agents">Agentes</a>',
    'href="#servers">Servers</a>': 'href="#servers">Servidores</a>',
    'href="#buy">Price</a>': 'href="#buy">Precio</a>',
    '<html lang="en">': '<html lang="es">',
    'href="icon.png"': 'href="../icon.png"',
    'src="icon.png"': 'src="../icon.png"',
    'src="img/': 'src="../img/',
    'fetch("price.json"': 'fetch("../price.json"',
    '<a href="es/index.html" hreflang="es" lang="es">Español</a>': '<a href="../index.html" hreflang="en" lang="en">English</a>',
    'const LOCALE = "en-US";': 'const LOCALE = "es-419";',
    '{ month: "/ month", year: "/ year", once: "one-time payment" }': '{ month: "/ mes", year: "/ año", once: "pago único" }',
    "The terminal for working with agents": "La terminal para trabajar con agentes",
    "Leave your agents working in several tabs. gTerm tells you when one needs you and lays out the answer so it is easy to read.": "Deja a tus agentes trabajando en varias pestañas. gTerm te avisa cuando uno te necesita y te muestra la respuesta ya ordenada.",
    't:"Fix the login"': 't:"Arreglar el login"',
    't:"Renew certificates"': 't:"Renovar certificados"',
    "Renew certificates<br>Renew 3 certificates on prod-eu-1?": "Renovar certificados<br>¿Renuevo 3 certificados en prod-eu-1?",
    "No downtime. Next check in 60 days.": "Sin interrupciones. Próxima revisión en 60 días.",
    "<h2>Certificates renewed</h2>": "<h2>Certificados renovados</h2>",
    "<th>Domain</th><th>Before</th><th>Now</th>": "<th>Dominio</th><th>Antes</th><th>Ahora</th>",
    "<td>2 days</td>": "<td>2 días</td>",
    "<td>4 days</td>": "<td>4 días</td>",
    "<td>5 days</td>": "<td>5 días</td>",
    '<td class="g">90 days</td>': '<td class="g">90 días</td>',
    "Renewing on prod-eu-1.": "Renovando en prod-eu-1.",
    "&gt; After login, people land on the home page": "&gt; Al entrar, el login vuelve a la página de inicio",
    "Checking how the original page is saved.": "Reviso cómo se guarda la página de origen.",
    "&gt; Renew the certificates that are about to expire": "&gt; Renueva los certificados que estén por vencer",
    "Found 3 that expire this week.": "Encontré 3 que vencen esta semana.",
    '<span class="w">Read</span>': '<span class="w">Leer</span>',
    '<span class="w">Edit</span>': '<span class="w">Editar</span>',
    '<span class="w">Test</span>': '<span class="w">Probar</span>',
    '<span class="o">Renew 3 certificates on prod-eu-1?</span>': '<span class="o">¿Renuevo 3 certificados en prod-eu-1?</span>',
    "1. Yes, renew them": "1. Sí, renuévalos",
    "2. Not yet": "2. Todavía no",
    "Beta. For macOS 15 or later, on Apple Silicon.": "Beta. Para macOS 15 o posterior, con Apple Silicon.",
    "How to open it the first time": "Cómo abrirla la primera vez",
    "How do I open the beta the first time?": "¿Cómo abro la beta la primera vez?",
    "Apple has not verified this beta yet, so macOS blocks it once. Drag gTerm to Applications, open it and click Done in the warning. Then go to System Settings → Privacy &amp; Security, scroll down and click Open Anyway. After that it opens normally.": "Apple aún no ha verificado esta beta, así que macOS la bloquea una vez. Arrastra gTerm a Aplicaciones, ábrela y haz clic en OK en la advertencia. Luego ve a Ajustes del Sistema → Privacidad y seguridad, baja y haz clic en Abrir igualmente. Después se abre con normalidad.",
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
