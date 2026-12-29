#!/usr/bin/env python3
"""Ставит кнопку «Подключить» внутрь готовых html-страниц сайта.

У страниц в `garmin/` и `calc/` генераторов в `source/sitebuild/pages/`
нет вовсе — они правятся прямо в html. Для них этот скрипт и заведён:
правило места общее со сборщиком и лежит в
`source/sitebuild/inline_cta.py`, здесь только обвязка над файлами.

Текст врезки берётся из нижнего блока `.cta` самой страницы — его
надкнопочная строка, подпись кнопки и адрес с её собственным `?start=`.
Ничего нового скрипт не сочиняет: нет блока `.cta` со ссылкой в бота —
страница пропускается с явным сообщением, а не с выдуманной ссылкой.

Применение (пути — относительно корня репозитория или абсолютные):

    python3 -I scripts/inline-cta.py garmin/vo2max.html          # предпросмотр
    python3 -I scripts/inline-cta.py --write garmin/vo2max.html  # записать
    python3 -I scripts/inline-cta.py --remove --write garmin/vo2max.html

Файлы называются явно, маски по каталогу нет намеренно: массовая
вставка по сайту — отдельное решение с отдельным проходом барьеров, а
не побочный эффект запуска скрипта без аргументов.

Идемпотентность: повторный прогон вырезает прежнюю врезку по меткам и
ставит её заново — файл выходит байт в байт тем же.
"""
from __future__ import annotations

import argparse
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "source" / "sitebuild"))

import inline_cta  # noqa: E402

BTN = re.compile(r'<a class="btn" href="(https://t\.me/[^"]+)"[^>]*>(.*?)</a>', re.S)
KICKER = re.compile(r'<div class="kicker">(.*?)</div>', re.S)


def footer_cta(text: str) -> tuple[str, str, str] | None:
    """Надкнопочная строка, подпись кнопки и адрес из нижнего блока страницы."""
    head = re.search(r'<div class="cta"[^>]*>', text)
    if not head:
        return None
    tail = text[head.end():]
    btn = BTN.search(tail)
    kicker = KICKER.search(tail)
    if not btn or not kicker:
        return None
    label = re.sub(r"\s+", " ", btn.group(2)).strip()
    return re.sub(r"\s+", " ", kicker.group(1)).strip(), label, btn.group(1)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("pages", nargs="+", help="html-файлы страниц")
    ap.add_argument("--write", action="store_true", help="записать изменения")
    ap.add_argument("--remove", action="store_true", help="снять врезки, не ставить новые")
    args = ap.parse_args()

    failed = 0
    for name in args.pages:
        path = pathlib.Path(name)
        if not path.is_absolute():
            path = ROOT / name
        rel = path.relative_to(ROOT) if path.is_relative_to(ROOT) else path
        if not path.is_file():
            print(f"❌ нет файла: {rel}", file=sys.stderr)
            failed += 1
            continue

        old = path.read_text(encoding="utf-8")

        if args.remove:
            new, where = inline_cta.strip(old), []
        else:
            cta = footer_cta(old)
            if cta is None:
                print(
                    f"❌ {rel}: нижнего блока .cta со ссылкой в бота нет — "
                    "брать подпись и `?start=` неоткуда, страница пропущена",
                    file=sys.stderr,
                )
                failed += 1
                continue
            kicker, label, href = cta
            new, where = inline_cta.apply(old, kicker=kicker, label=label, href=href)

        if new == old:
            print(f"без изменений: {rel}")
            continue
        if args.write:
            path.write_text(new, encoding="utf-8")
        verb = "записано" if args.write else "изменится"
        if where:
            print(f"{verb}: {rel} — врезок {len(where)}, перед заголовками:")
            for t in where:
                print(f"    • {t}")
        else:
            print(f"{verb}: {rel} — врезки сняты")

    if not args.write:
        print("\nЭто предпросмотр. Записать: --write")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
