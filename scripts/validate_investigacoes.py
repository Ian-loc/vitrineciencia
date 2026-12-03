#!/usr/bin/env python3
"""Validate the public educational investigation pages and their local dependencies."""
from __future__ import annotations
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse
ROOT = Path(__file__).resolve().parents[1]
PAGES = {
 "investigacoes.html":"https://ian-loc.github.io/vitrineciencia/investigacoes.html",
 "investigacoes/dinamica-termica.html":"https://ian-loc.github.io/vitrineciencia/investigacoes/dinamica-termica.html",
 "investigacoes/ilhas-de-calor.html":"https://ian-loc.github.io/vitrineciencia/investigacoes/ilhas-de-calor.html",
 "investigacoes/sensoriamento-remoto.html":"https://ian-loc.github.io/vitrineciencia/investigacoes/sensoriamento-remoto.html",
 "investigacoes/estudo-de-caso-lavras.html":"https://ian-loc.github.io/vitrineciencia/investigacoes/estudo-de-caso-lavras.html",
}
class Audit(HTMLParser):
 def __init__(self):
  super().__init__(); self.lang=""; self.mains=0; self.h1s=0; self.skip=False; self.canonical=[]; self.og=[]; self.refs=[]; self.external=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs); rel=(a.get("rel") or "").split()
  if tag=="html": self.lang=a.get("lang","")
  if tag=="main": self.mains+=1
  if tag=="h1": self.h1s+=1
  if tag=="a" and "skip" in (a.get("class") or "").split() and (a.get("href") or "").startswith("#"): self.skip=True
  if tag=="link" and "canonical" in rel: self.canonical.append(a.get("href",""))
  if tag=="meta" and a.get("property")=="og:url": self.og.append(a.get("content",""))
  ref=a.get("src") if tag=="script" else a.get("href") if tag=="link" else None
  if not ref or ref.startswith(("#","data:","mailto:","tel:")): return
  p=urlparse(ref)
  if p.scheme or p.netloc:
   if tag=="script" or (tag=="link" and "stylesheet" in rel): self.external.append(ref)
  elif p.path: self.refs.append(p.path)
def fail(message): raise SystemExit("ERRO: "+message)
for relative,canonical in PAGES.items():
 path=ROOT/relative
 if not path.exists() or path.stat().st_size==0: fail("página ausente ou vazia: "+relative)
 content=path.read_text(encoding="utf-8"); audit=Audit(); audit.feed(content)
 if audit.lang!="pt-BR" or audit.mains!=1 or audit.h1s!=1 or not audit.skip: fail(relative+": idioma, main, h1 ou skip-link inválido")
 if audit.canonical!=[canonical] or audit.og!=[canonical]: fail(relative+": canonical/og:url ausente ou divergente")
 if audit.external: fail(relative+": dependência externa de CSS/JS: "+str(audit.external))
 for ref in audit.refs:
  if ref.startswith("../registros/") or ref.startswith("registros/"): continue
  target=(path.parent/ref).resolve()
  if ROOT not in target.parents and target!=ROOT: fail(relative+": referência local escapa do repositório: "+ref)
  if not target.exists(): fail(relative+": referência local ausente: "+ref)
 if "investigacoes.js" not in content: fail(relative+": controlador interativo ausente")
for asset in ("assets/investigacoes.css","assets/investigacoes.js","assets/investigacoes/figura-contexto-termico.png","assets/investigacoes/figura-composicao-paisagem.png","assets/investigacoes/figura-perfil-radial-lst.png"):
 if not (ROOT/asset).exists() or (ROOT/asset).stat().st_size==0: fail("ativo ausente: "+asset)
for relative in ("investigacoes/dinamica-termica.html","investigacoes/ilhas-de-calor.html","investigacoes/sensoriamento-remoto.html"):
 content=(ROOT/relative).read_text(encoding="utf-8")
 if "data-quiz-choice" not in content or "data-quiz-feedback" not in content: fail(relative+": quiz/feedback ausente")
case=(ROOT/"investigacoes/estudo-de-caso-lavras.html").read_text(encoding="utf-8")
if "Arquivo produzido automaticamente por ChatGPT" in case: fail("texto interno permaneceu no estudo de caso")
if "Silva et al. (2026)" not in case or "registros/dr0007/" not in case or "registros/dr0019/" not in case: fail("conexão entre literatura, caso e catálogo ausente")
if "drive.google.com" in case: fail("link privado do Drive permaneceu no estudo de caso")
if len(re.findall(r"<img\b",case,flags=re.I))<3: fail("figuras originais do guia não foram preservadas")
print("OK: cinco páginas educativas, quizzes, figuras originais, navegação e dependências locais validados")
