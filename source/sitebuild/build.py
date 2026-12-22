#!/usr/bin/env python3
"""Общий сборщик страниц очереди наполнения сайта (декабрь 2026).

Одна страница = один файл в `pages/<slug>.py` со словарём PAGE. Вёрстка,
типографика, шапка, разметка @graph и FAQ собираются здесь, чтобы шестнадцать
страниц не разъехались по оформлению и чтобы видимый FAQ и JSON-LD физически
не могли разойтись: оба рождаются из одного списка.

  python3 -I build.py pages/sportivnye-chasy.py [--out /путь/к/fizkult-landing]

🔴 Сторож `check-structured-data.py` ищет FAQ по ГОЛОМУ `<h2>Частые вопросы</h2>`:
якорь ставится отдельным `<span id="faq"></span>`, иначе сторож видит ноль
вопросов при непустой разметке. Здесь это зашито.
"""
from __future__ import annotations

import html
import io
import json
import os
import runpy
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CSS = io.open(os.path.join(HERE, "_css.txt"), encoding="utf-8").read()
SITE = "https://fizkult.ai"


def render(p: dict) -> str:
    slug = p["slug"]
    url = f"{SITE}/{slug}"
    faq = p["faq"]
    date = p.get("date", "2026-12-21")

    faq_html = "\n".join(
        f"  <p><b>{html.escape(q)}</b><br>{html.escape(a)}</p>" for q, a in faq)

    router_html = "\n".join(
        f'    <li><a href="{href}"><b>{name}</b></a> — {tail}.</li>'
        for href, name, tail in p["router"])

    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "Article",
             "headline": p["title"],
             "description": p["desc"],
             "inLanguage": "ru",
             "datePublished": date,
             "dateModified": date,
             "mainEntityOfPage": url,
             "image": f"{SITE}/assets/og/og-share-v2.png",
             "author": {"@type": "Organization", "name": "Физкульт", "url": f"{SITE}/"},
             "publisher": {"@type": "Organization", "name": "Физкульт", "url": f"{SITE}/"},
             "about": p["about"]},
            {"@type": "FAQPage",
             "mainEntity": [
                 {"@type": "Question", "name": q,
                  "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]},
        ],
    }

    body = f"""<div class="wrap">
  <div class="topbar">
    <div class="kicker">{p["kicker"]}</div>
    <a class="home" href="/">FIZKULT.AI</a>
  </div>

  <h1>{p["h1"]}</h1>
  <p class="lead">{p["lead"]}</p>

  <div class="router">
    <h3>Коротко по разделам</h3>
    <ul>
{router_html}
    </ul>
  </div>

{p["body"]}

  <span id="faq"></span>
  <h2>Частые вопросы</h2>
  <div class="faq">
{faq_html}
  </div>

  <h2 id="sources">Откуда это известно</h2>
  <p class="src">{p["sources"]}</p>

  <div class="cta">
    <div class="kicker">{p.get("cta_kicker", "Семь дней полного Pro")}</div>
    <h2>{p["cta_h2"]}</h2>
    {p["cta_body"]}
    <a class="btn" href="{p.get("cta_url", f'https://t.me/fizkult_ai_bot?start={p["start"]}')}">{p.get("cta_btn", "Открыть бота в Telegram →")}</a>
  </div>

  <p class="back"><a href="/">← На главную</a>{p.get("back_extra", "")}</p>
</div>"""

    return f"""<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{p["title"]}</title>
<meta name="description" content="{p["desc"]}">
<link rel="canonical" href="{url}">
<link rel="icon" href="/assets/favicon/favicon-32.png">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Физкульт">
<meta property="og:locale" content="ru_RU">
<meta property="og:title" content="{p["title"]}">
<meta property="og:description" content="{p["ogdesc"]}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/og/og-share-v2.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Физкульт — личный тренер в Telegram">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{p["title"]}">
<meta name="twitter:description" content="{p["ogdesc"]}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Geist:wght@400;600;700;900&family=Geist+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
{CSS}
</style>
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=2)}
</script>
</head>
<body>
{body}
</body>
</html>
"""


def main() -> None:
    args = [a for a in sys.argv[1:]]
    out_root = "/Users/faz_claude/projects/fizkult-landing"
    if "--out" in args:
        i = args.index("--out")
        out_root = args[i + 1]
        del args[i:i + 2]
    for path in args:
        page = runpy.run_path(path)["PAGE"]
        dest = os.path.join(out_root, page["slug"] + ".html")
        text = render(page)
        io.open(dest, "w", encoding="utf-8").write(text)
        print("written", len(text.encode()), "bytes ->", dest)


if __name__ == "__main__":
    main()
