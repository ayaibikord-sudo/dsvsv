#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
PARAVEDA · Command Center — Build script
========================================
Injecte le thème visuel "Command Center" (cc-theme.css) + l'horloge temps réel
dans CRM.html, SANS toucher au code ni aux fonctions du CRM d'origine.

Principe de non-régression :
  - Aucune ligne du bundle React n'est modifiée.
  - On AJOUTE uniquement : un <style> à la fin du <head> et un <script>
    d'horloge après <div id="root"></div>.
  - Le thème est 100% cosmétique (CSS par-dessus les classes Tailwind).

Usage :  python3 build_theme.py
"""
import io
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
CRM = os.path.join(HERE, "CRM.html")
CSS = os.path.join(HERE, "cc-theme.css")

CLOCK_SCRIPT = """
<script>
/* PARAVEDA · Command Center — horloge temps réel (overlay hors React, purement visuel) */
(function(){try{
  var el=document.createElement('div');el.id='cc-clock';
  el.innerHTML='<span class="cc-dot"></span><span class="cc-t">--:--:--</span><span class="cc-d"></span>';
  document.body.appendChild(el);
  function pad(n){return (n<10?'0':'')+n}
  function tick(){
    var d=new Date();
    var t=el.querySelector('.cc-t'); if(t) t.textContent=pad(d.getHours())+':'+pad(d.getMinutes())+':'+pad(d.getSeconds());
    var dd=el.querySelector('.cc-d'); if(dd) dd.textContent=d.toLocaleDateString('en-GB',{day:'2-digit',month:'short',year:'numeric'});
  }
  tick(); setInterval(tick,1000);
}catch(e){}})();
</script>
"""

MARK_THEME = 'id="cc-command-center-theme"'
MARK_CLOCK = 'cc-clock'


def main() -> None:
    with io.open(CRM, "r", encoding="utf-8") as f:
        html = f.read()
    with io.open(CSS, "r", encoding="utf-8") as f:
        css = f.read()

    style_block = '<style id="cc-command-center-theme">\n' + css + '\n</style>\n'

    # Retire une éventuelle injection précédente (idempotent).
    html = re.sub(r'<style id="cc-command-center-theme">.*?</style>\s*', '', html, count=1, flags=re.S)

    # Injection à la toute fin du <head> (le vrai ; le bundle contient un faux
    # </head> dans un template SheetJS => on vise la DERNIÈRE occurrence).
    i = html.rfind('</head>')
    if i == -1:
        raise SystemExit("</head> introuvable dans CRM.html")
    html = html[:i] + '\n' + style_block + html[i:]

    # Horloge après le conteneur React (hors #root => jamais touché par React).
    # Idempotent : on remplace tout entre le conteneur root et </body>.
    root = '<div id="root"></div>'
    body_end = html.rfind('</body>')
    if body_end == -1:
        raise SystemExit("</body> introuvable dans CRM.html")
    html = re.sub(
        r'(<div id="root"></div>).*?(</body>)',
        lambda m: m.group(1) + '\n' + CLOCK_SCRIPT + m.group(2),
        html,
        count=1,
        flags=re.S,
    )

    with io.open(CRM, "w", encoding="utf-8") as f:
        f.write(html)

    print("OK — thème injecté dans CRM.html")
    print("  taille :", len(html), "octets")
    print("  thème  :", MARK_THEME in html)
    print("  horloge:", MARK_CLOCK in html)


if __name__ == "__main__":
    main()
