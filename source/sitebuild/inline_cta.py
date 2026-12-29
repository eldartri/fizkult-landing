#!/usr/bin/env python3
"""Кнопка «Подключить» внутри статьи — один дом для правила вставки.

Зачем. У страницы ровно одна дверь в бота — блок `.cta` в самом низу.
Медианный разбор в `/garmin/` весит около 47 КБ и несёт шестнадцать `h2`:
до нижнего блока человек доходит редко, и призыв до него не доезжает.
Эта вставка ставит ту же дверь между разделами длинной статьи.

Почему модуль, а не две реализации. Страницы сайта рождаются двумя
способами: генератором (`source/sitebuild/build.py` + `pages/*.py`) и
прямой правкой html (всё, что в `garmin/` и `calc/`, — у них генераторов
нет вовсе). Правило «где именно встаёт кнопка» должно быть одно, иначе
через месяц оно разойдётся на две разные выдумки. Поэтому правило живёт
здесь, а сборщик и скрипт `scripts/inline-cta.py` только зовут `apply`.

🔴 Текст кнопки НЕ придумывается. Врезка собирается из надкнопочной
строки и подписи кнопки того самого блока `.cta`, который уже стои́т на
этой странице внизу, и ведёт по тому же адресу с тем же `?start=`.
Новых утверждений о продукте врезка не вносит ни одного — а значит, не
может протухнуть отдельно от страницы и не нуждается в отдельном проходе
барьеров. Захотелось своей строки во врезке — это новый внешний текст,
он идёт через brand-guardian и red-team, как любой другой.

Правило места:
  • считаются только `h2` верхнего уровня (начало строки, отступ ≤ 2
    пробела, та же глубина вложенности, что у первого заголовка) — так
    кнопка физически не может оказаться внутри таблицы, `.box`,
    `.answer`, `.msg` или любого другого контейнера;
  • служебный хвост (частые вопросы, коротко, граница, источники, сам
    нижний `.cta`) в счёт не идёт — врезка живёт только в теле статьи;
  • меньше шести заголовков в теле — не вставляем вовсе: на короткой
    странице нижняя кнопка и так видна;
  • две точки: ближайший заголовок к трети текста и к ~62 % — и не
    ближе двух заголовков друг к другу, не перед первым заголовком, не
    перед последним и не в последней четверти (там уже нижний блок);
  • вставка идёт ПЕРЕД заголовком, то есть на шве разделов, а не внутри
    мысли.

Идемпотентность: `apply` сначала вырезает свою прежнюю врезку по меткам
и только потом ставит свежую. Повторный прогон даёт тот же файл байт в
байт.
"""
from __future__ import annotations

import re

OPEN_MARK = "<!-- fk-inline-cta -->"
CLOSE_MARK = "<!-- /fk-inline-cta -->"

# Прежняя врезка вырезается вместе с отступом первой строки и переводом
# строки после последней — ровно тем, что добавляет вставка ниже.
EXISTING = re.compile(
    r"[ \t]*" + re.escape(OPEN_MARK) + r".*?" + re.escape(CLOSE_MARK) + r"[ \t]*\n?",
    re.DOTALL,
)

# Меньше этого числа заголовков в теле — страница короткая, не трогаем.
MIN_HEADINGS = 6
# Доли длины тела, около которых хочется видеть кнопку.
TARGETS = (0.33, 0.62)
# Дальше этой доли не ставим: там уже виден нижний блок.
MAX_FRACTION = 0.75
# Минимальное расстояние между врезками, в заголовках.
MIN_GAP = 2

# Служебный хвост статьи. «Коротко» в список не входит осознанно: в
# разборах Garmin оно стои́т после «Частых вопросов» (то есть уже за
# границей), а в страницах генератора — первым разделом тела.
TERMINAL = re.compile(
    r"<h2[^>]*>\s*(?:"
    r"Частые вопросы|Frequently asked questions"
    r"|Откуда это известно|Источники|Sources"
    r"|Где проходит граница|Where the line runs"
    r")"
)
FOOTER_CTA = re.compile(r'<div class="cta"')

# Заголовок верхнего уровня: начало строки, отступ не больше двух пробелов.
HEADING = re.compile(r"^[ \t]{0,2}<h2\b[^>]*>(.*?)</h2>", re.MULTILINE | re.DOTALL)

# Контейнеры, по которым считается глубина вложенности. Все они в нашей
# вёрстке закрываются явно, поэтому баланс открытий и закрытий — честная
# глубина. `p`, `li`, `td` сюда не входят: их закрывают не всегда.
BLOCK = re.compile(
    r"<(/?)(div|table|ul|ol|dl|blockquote|details|section|aside|figure|nav|form)\b",
    re.IGNORECASE,
)

TAGS = re.compile(r"<[^>]+>")


def _depth(text: str, pos: int) -> int:
    depth = 0
    for m in BLOCK.finditer(text, 0, pos):
        depth += -1 if m.group(1) else 1
    return depth


def strip(text: str) -> str:
    """Убрать все врезки, оставив страницу как была."""
    return EXISTING.sub("", text)


def render(kicker: str, label: str, href: str, indent: str = "  ") -> str:
    """Разметка одной врезки.

    Стили — строкой в атрибуте, без единого нового класса. Причина
    механическая: css у разборов `garmin/` лежит копией внутри каждой из
    44 страниц, а у страниц генератора — в `_css.txt`. Новый класс
    пришлось бы завести в 45 местах и держать их согласованными. Все
    использованные переменные (`--ink`, `--bg`, `--accent`) объявлены в
    обоих наборах.
    """
    rows = [
        OPEN_MARK,
        '<div class="inline-cta" style="margin:40px 0;padding:18px 20px;'
        'background:var(--ink);color:var(--bg);">',
        f'  <div class="kicker" style="color:#E8A79F;">{kicker}</div>',
        f'  <a class="btn" href="{href}" style="display:inline-block;margin-top:10px;'
        "padding:12px 20px;background:var(--accent);color:#fff;text-decoration:none;"
        f'font-weight:700;letter-spacing:.02em;">{label}</a>',
        "</div>",
        CLOSE_MARK,
    ]
    return "".join(indent + row + "\n" for row in rows)


def plan(text: str, min_headings: int = MIN_HEADINGS) -> list[re.Match]:
    """Заголовки, перед которыми встанут врезки. Пусто — страница коротка."""
    start = 0
    h1 = re.search(r"</h1>", text)
    if h1:
        start = h1.end()

    end = len(text)
    for pattern in (TERMINAL, FOOTER_CTA):
        m = pattern.search(text, start)
        if m:
            end = min(end, m.start())
    span = end - start
    if span <= 0:
        return []

    heads = [m for m in HEADING.finditer(text) if start <= m.start() < end]
    if len(heads) < min_headings:
        return []
    base = _depth(text, heads[0].start())
    heads = [m for m in heads if _depth(text, m.start()) == base]
    if len(heads) < min_headings:
        return []

    usable = [
        (i, m)
        for i, m in enumerate(heads)
        if 0 < i < len(heads) - 1 and (m.start() - start) / span <= MAX_FRACTION
    ]
    chosen: list[tuple[int, re.Match]] = []
    for target in TARGETS:
        want = start + target * span
        pool = [p for p in usable if all(abs(p[0] - c[0]) >= MIN_GAP for c in chosen)]
        if not pool:
            continue
        chosen.append(min(pool, key=lambda p: abs(p[1].start() - want)))
    chosen.sort(key=lambda p: p[1].start())
    return [m for _, m in chosen]


def title(match: re.Match) -> str:
    return re.sub(r"\s+", " ", TAGS.sub("", match.group(1))).strip()


def apply(text: str, *, kicker: str, label: str, href: str,
          min_headings: int = MIN_HEADINGS) -> tuple[str, list[str]]:
    """Поставить врезки. Возвращает новый текст и заголовки, перед которыми встали."""
    text = strip(text)
    points = plan(text, min_headings)
    if not points:
        return text, []
    out = text
    for match in reversed(points):
        indent = re.match(r"[ \t]*", match.group(0)).group(0)
        out = out[: match.start()] + render(kicker, label, href, indent) + out[match.start():]
    return out, [title(m) for m in points]
