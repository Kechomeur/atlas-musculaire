"""Fabrique la version installable (iPhone, GitHub Pages) dans docs/.

index.html reste la source unique : c'est aussi la page publiée sur claude.ai,
qui ajoute elle-même l'en-tête du document. Ce script ajoute cet en-tête,
le manifeste et le cache hors ligne. À relancer après chaque modification :
    python3 build.py
"""
import hashlib
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).parent
DOCS = ROOT / "docs"
src = (ROOT / "index.html").read_text(encoding="utf-8")

title = re.search(r"<title>(.*?)</title>", src).group(1)
body = re.sub(r"<title>.*?</title>\n?", "", src, count=1)
head_links, rest = [], []
for line in body.split("\n"):
    (head_links if line.startswith(("<meta", "<link")) else rest).append(line)
body = "\n".join(rest)

app_version = re.search(r"APP_VERSION='([^']+)'", src).group(1)
version = app_version + "-" + hashlib.sha1(src.encode()).hexdigest()[:8]

page = f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="Atlas des muscles pour la musculation : fonctions animées, exercices, idées reçues et quiz.">
<meta name="theme-color" content="#f5efe3" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#161412" media="(prefers-color-scheme: dark)">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Atlas">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<link rel="manifest" href="manifest.webmanifest">
<link rel="apple-touch-icon" href="icons/icon-180.png">
<link rel="icon" type="image/png" sizes="192x192" href="icons/icon-192.png">
{chr(10).join(head_links)}
<style>:root{{-webkit-text-size-adjust:100%;text-size-adjust:100%}}html,body{{margin:0}}img{{max-width:100%}}[hidden]{{display:none!important}}body{{padding-left:0;padding-right:0}}</style>
</head>
<body>
{body}
<script>
if('serviceWorker' in navigator&&location.protocol==='https:'){{addEventListener('load',()=>navigator.serviceWorker.register('sw.js').catch(()=>{{}}))}}
</script>
</body>
</html>
"""
(DOCS / "index.html").write_text(page, encoding="utf-8")

manifest = {
    "name": "Atlas musculaire",
    "short_name": "Atlas",
    "description": "Fonctions des muscles pour la musculation, animées, avec exercices et quiz.",
    "lang": "fr",
    "start_url": "./",
    "scope": "./",
    "display": "standalone",
    "background_color": "#f5efe3",
    "theme_color": "#f5efe3",
    "icons": [
        {"src": "icons/icon-192.png", "sizes": "192x192", "type": "image/png"},
        {"src": "icons/icon-512.png", "sizes": "512x512", "type": "image/png"},
        {"src": "icons/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
    ],
}
(DOCS / "manifest.webmanifest").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")

sw = f"""// Cache hors ligne de l'Atlas musculaire. Version : {version}
const CACHE='atlas-{version}';
const FILES=['./','./index.html','./manifest.webmanifest','./icons/icon-180.png','./icons/icon-192.png','./icons/icon-512.png'];
self.addEventListener('install',e=>{{e.waitUntil(caches.open(CACHE).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting()))}});
self.addEventListener('activate',e=>{{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n!==CACHE).map(n=>caches.delete(n)))).then(()=>self.clients.claim()))}});
self.addEventListener('fetch',e=>{{
  const u=new URL(e.request.url);
  if(e.request.method!=='GET')return;
  if(u.origin===location.origin){{
    // Réseau d'abord pour la page (mises à jour), cache ensuite (hors ligne).
    e.respondWith(fetch(e.request).then(r=>{{const c=r.clone();caches.open(CACHE).then(x=>x.put(e.request,c));return r}}).catch(()=>caches.match(e.request,{{ignoreSearch:true}}).then(r=>r||caches.match('./index.html'))));
  }} else if(u.hostname.endsWith('gstatic.com')||u.hostname.endsWith('googleapis.com')){{
    e.respondWith(caches.match(e.request).then(r=>r||fetch(e.request).then(n=>{{const c=n.clone();caches.open(CACHE).then(x=>x.put(e.request,c));return n}})));
  }}
}});
"""
(DOCS / "sw.js").write_text(sw, encoding="utf-8")
(DOCS / ".nojekyll").write_text("", encoding="utf-8")
print("docs/ à jour, version", version)
