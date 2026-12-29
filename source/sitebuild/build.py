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
# Запуск идёт с `-I`, а он убирает каталог скрипта из путей импорта —
# соседний модуль надо подать явно, иначе `import inline_cta` не найдётся.
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import inline_cta  # noqa: E402

CSS = io.open(os.path.join(HERE, "_css.txt"), encoding="utf-8").read()
SITE = "https://fizkult.ai"


def render(p: dict) -> str:
    slug = p["slug"]
    url = f"{SITE}/{slug}"
    faq = p["faq"]
    # 🔴 Дата публикации ОБЯЗАТЕЛЬНА у каждой страницы. До 23.12.2026 здесь стоял
    # дефолт "2026-12-21", и все 28 страниц объявляли роботам и ИИ-агентам одну и
    # ту же дату публикации — включая выпущенные 22-го и 23-го. Свежесть для поиска
    # сигнал, и он врал. Дефолта больше нет: забыл дату — сборка падает.
    # `modified` необязателен; без него дата правки равна дате публикации.
    if "date" not in p:
        raise SystemExit(
            f"{slug}: нет ключа 'date' (дата публикации, ГГГГ-ММ-ДД). "
            "Правишь выпущенную страницу — обнови и 'modified'."
        )
    date = p["date"]
    modified = p.get("modified", date)

    faq_html = "\n".join(
        f"  <p><b>{html.escape(q)}</b><br>{html.escape(a)}</p>" for q, a in faq)

    # Точку ставит сборщик, но только если её нет: хвост, написанный с точкой
    # (а так писали двадцать пять страниц), иначе получает вторую. Дефект жил
    # в выпущенном виде и ни одним сторожем не ловился — он косметический.
    def _router_tail(tail: str) -> str:
        tail = tail.rstrip()
        return tail if tail.endswith((".", "!", "?", "…", ":")) else tail + "."

    router_html = "\n".join(
        f'    <li><a href="{href}"><b>{name}</b></a> — {_router_tail(tail)}</li>'
        for href, name, tail in p["router"])

    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "Article",
             "headline": p["title"],
             "description": p["desc"],
             "inLanguage": "ru",
             "datePublished": date,
             "dateModified": modified,
             "mainEntityOfPage": url,
             "url": url,
             "image": f"{SITE}/assets/og/og-share-v2.png",
             "author": {"@id": f"{SITE}/#org"},
             "publisher": {"@id": f"{SITE}/#org"},
             "isPartOf": {"@id": f"{SITE}/#website"},
             "about": p["about"],
             "keywords": ", ".join(p["about"])},
            {"@type": "FAQPage",
             "mainEntity": [
                 {"@type": "Question", "name": q,
                  "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]},
            # Хлебные крошки: поиск рисует ими путь под ссылкой вместо голого
            # адреса, а ИИ-агенту они говорят, частью чего является страница.
            {"@type": "BreadcrumbList",
             "itemListElement": [
                 {"@type": "ListItem", "position": 1, "name": "Физкульт",
                  "item": f"{SITE}/"},
                 {"@type": "ListItem", "position": 2, "name": p["h1"]},
             ]},
            {"@type": "Organization", "@id": f"{SITE}/#org",
             "name": "Физкульт", "alternateName": "FIZKULT.AI", "url": f"{SITE}/",
             "logo": {"@type": "ImageObject",
                      "url": f"{SITE}/assets/favicon/favicon-32.png",
                      "width": 32, "height": 32},
             "email": "hello@fizkult.ai",
             "sameAs": ["https://t.me/fizkult_ai_bot"]},
            {"@type": "WebSite", "@id": f"{SITE}/#website",
             "name": "Физкульт", "url": f"{SITE}/", "inLanguage": "ru",
             "publisher": {"@id": f"{SITE}/#org"}},
        ],
    }

    # Нижний блок призыва и врезки внутри статьи берут одни и те же три
    # значения — чтобы подпись кнопки и `?start=` не могли разойтись между
    # низом страницы и её серединой.
    cta_kicker = p.get("cta_kicker", "Семь дней полного Pro")
    cta_btn = p.get("cta_btn", "Открыть бота в Telegram →")
    cta_url = p.get("cta_url", f'https://t.me/fizkult_ai_bot?start={p["start"]}')

    # Кнопка внутри статьи: до нижнего блока на длинной странице доходят
    # немногие. Правило места — `inline_cta.py`; короткая страница (меньше
    # шести `h2` в теле) остаётся без врезок сама. Отключить на отдельной
    # странице: `"inline_cta": False` в её PAGE.
    article = p["body"]
    if p.get("inline_cta", True):
        article, _ = inline_cta.apply(
            article, kicker=cta_kicker, label=cta_btn, href=cta_url)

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

{article}

  <span id="faq"></span>
  <h2>Частые вопросы</h2>
  <div class="faq">
{faq_html}
  </div>

  <h2 id="sources">Откуда это известно</h2>
  <p class="src">{p["sources"]}</p>

  <div class="cta">
    <div class="kicker">{cta_kicker}</div>
    <h2>{p["cta_h2"]}</h2>
    {p["cta_body"]}
    <a class="btn" href="{cta_url}">{cta_btn}</a>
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
<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1">
<link rel="canonical" href="{url}">
<meta property="article:published_time" content="{date}">
<meta property="article:modified_time" content="{modified}">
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
