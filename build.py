"""Build static redirect pages for the routes previously served by MkDocs."""

from html import escape
from pathlib import Path

destination = "https://pressjet.dev/docs"
site = Path("site")
routes = Path("paths.txt").read_text().splitlines()
for route in [*routes, "/404.html"]:
    target = destination + (route if route != "/404.html" else "/")
    page = site / route.lstrip("/")
    if route.endswith("/"):
        page /= "index.html"
    page.parent.mkdir(parents=True, exist_ok=True)
    page.write_text(f"""<!doctype html>
<html lang="en">
<meta charset="utf-8">
<title>PressJet documentation</title>
<link rel="canonical" href="{escape(target)}">
<script>location.replace("{destination}" + location.pathname + location.search + location.hash);</script>
<meta http-equiv="refresh" content="0; url={escape(target)}">
<a href="{escape(target)}">Open the PressJet documentation</a>
</html>
""")
