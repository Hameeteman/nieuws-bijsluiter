"""Zet de inleiding, de uitnodiging en de anonieme teller in de openbare demo (docs/index.html), niet in de skill."""
import pathlib
hier = pathlib.Path(__file__).resolve().parent
p = hier.parent / "docs" / "index.html"
h = p.read_text(encoding="utf-8")
for plek, stuk in (('<div id="ixtop"></div>', "intro.html"), ('<section id="lead">', "uitnodiging.html"), ("</body>", "teller.html")):
    assert h.count(plek) == 1, plek
    h = h.replace(plek, (hier / stuk).read_text(encoding="utf-8") + plek)
p.write_text(h, encoding="utf-8")
