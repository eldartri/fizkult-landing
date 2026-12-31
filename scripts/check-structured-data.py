#!/usr/bin/env python3
"""Сторож разметки для поисковиков и ИИ.

Разметка `application/ld+json` — это текст, который поисковик и ИИ показывают
человеку ДО перехода на сайт. Она живёт в шапке и не видна глазами, поэтому
расходится с видимой страницей молча: цену поправили в карточке, ответ в FAQ
переписали — а в разметке остался прошлый. Для Яндекса и Google такое
расхождение не опечатка, а обман, и карается оно не предупреждением.

Заведён 29.10.2026 вместе с самой разметкой.

    python3 scripts/check-structured-data.py

Что проверяет:
  1. каждый блок ld+json — валидный JSON;
  2. вопросы и ответы FAQPage совпадают с видимым текстом секции «Вопросы»
     на той же странице, до знака;
  3. каждая цена из SoftwareApplication встречается на самой странице;
  4. карта сайта и страницы сходятся: всё из `sitemap.xml` отвечает сама за
     себя `canonical`, ничего закрытого `noindex` в карте нет.
  5. у каждой статьи Garmin есть Article, BreadcrumbList и две языковые
     версии в карте сайта. Оглавления и llms.txt включают все статьи.

Выход 0 — сходится. Выход 1 — расхождение, каждое названо поимённо.
"""

from __future__ import annotations

import json
import pathlib
import re
import sys
from html import unescape
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent.parent

LDJSON = re.compile(r'<script type="application/ld\+json">(.*?)</script>', re.S)

# Страницы, у которых есть секция вопросов и разметка FAQPage.
# Две формы секции: на лендинге — `<section id="faq">` с `<details>`,
# в разборах — заголовок «Частые вопросы» и абзацы `<b>вопрос</b><br>ответ`.
# До 21.11.2026 здесь стояли только два лендинга, и FAQ пяти разборов
# не сверялся ни разу: разметка могла разойтись с текстом молча, а это ровно
# тот случай, когда агент цитирует нас словами, которых на странице нет.
# 20.12.2026 к списку добавлена коммерческая страница в корне: она лежит не в
# каталоге разборов, поэтому автосбором ниже не ловится, и её FAQ остался бы
# несверенным — ровно та дыра, которую закрывали 21.11.
FAQ_PAGES = [
    # 31.12.2026 — партия «чужие баллы»: разборы метрик Strava, Google Health
    # и Samsung. Лежат в корне, автосбором ниже не ловятся, поэтому поимённо.
    "strava-relative-effort.html",
    "strava-fitness-freshness.html",
    "strava-gap.html",
    "fitbit-readiness-score.html",
    "fitbit-sleep-score.html",
    "fitbit-active-zone-minutes.html",
    "samsung-energy-score.html",
    "fizkult-dlya-trenera.html",
    "en/apple-watch-vo2-max.html",
    "en/apple-watch-training-load.html",
    "en/apple-watch-vitals.html",
    "en/coros-training-status.html",
    "en/coros-evolab.html",
    "en/coros-marathon-level.html",
    "en/coros-recovery-timer.html",
    "en/coros-running-fitness-vo2max.html",
    "en/coros-weekly-training-load.html",
    "en/hammerhead-karoo.html",
    "en/power-meters.html",
    "en/hrv-measurement-protocol.html",
    "en/carbon-plated-shoes.html",
    "en/cold-water-immersion.html",
    "en/ring-or-watch.html",
    "en/oura-readiness-score.html",
    "en/polar-fitness-test.html",
    "en/polar-nightly-recharge.html",
    "en/polar-orthostatic-test.html",
    "en/polar-running-index.html",
    "en/polar-sleep-score.html",
    "en/polar-training-load-pro.html",
    "en/rmssd-vs-sdnn.html",
    "en/sauna-and-endurance.html",
    "en/suunto-resources.html",
    "en/suunto-epoc-training-effect.html",
    "en/suunto-tss-and-form.html",
    "en/wahoo-elemnt-data.html",
    "en/whoop-strain-and-recovery.html",
    "index.html",
    "en/index.html",
    "ai-trener-po-begu.html",
    "plans.html",
    "onlajn-trener.html",
    "velotrenirovki.html",
    "analiz-trenirovki.html",
    "beg-s-nulya.html",
    "podgotovka-k-polumarafonu.html",
    "sportivnye-chasy.html",
    "chasy-kakie-dannye-otdayut.html",
    "chto-chasy-znayut-o-sne.html",
    "tochnost-gps-v-chasah.html",
    "odna-probezhka-raznye-chisla.html",
    "variabelnost-pulsa.html",
    "chasy-stress.html",
    "puls-pokoya.html",
    "kalorii-na-trenirovke.html",
    "porog-laktata.html",
    "gotovnost-k-trenirovke.html",
    "dreif-pulsa.html",
    "maksimalnyj-puls.html",
    "aerobnaya-baza.html",
    "razgruzochnaya-nedelya.html",
    "rost-nedelnogo-obema.html",
    "beg-5-km.html",
    "podgotovka-k-marafonu.html",
    "polya-trenirovki-v-chasah.html",
    "apple-watch-dlya-bega.html",
    "puls-zapyastie-ili-nagrudnyj.html",
    "garmin-connect.html",
    "trenirovki-po-pulsu.html",
    "trenirovki-po-plavaniyu.html",
    "trener-v-telegram.html",
    "dnevnik-trenirovok.html",
    "silovye-trenirovki.html",
    "beg-10-km.html",
    "forma-i-ustalost.html",
    "kak-sostavit-plan-trenirovok.html",
    "trenirovki-zimoj.html",
    "vosstanovlenie-posle-trenirovki.html",
    "dlinnaya-probezhka.html",
    "intervalnye-trenirovki-beg.html",
    "tempovyj-beg.html",
    "kadens-v-bege.html",
    "vosstanovitelnyj-beg.html",
    "beg-v-zharu.html",
    "zhivoj-trener-i-ii-trener.html",
    "sertifikat-trenera.html",
    "professiya-onlajn-trener.html",
    "trener-i-gruppa.html",
    "intervaly-na-velosipede.html",
    "zony-moshchnosti.html",
    "razminka-i-zaminka.html",
    "ftp-test.html",
    "dlinnaya-velopoezdka.html",
    "pervyj-triatlon.html",
    "brik-trenirovki.html",
    "zwift.html",
    "zwift-vatty-i-stanok.html",
    "zapis-plavaniya-v-basseyne.html",
    "plavanie-na-otkrytoy-vode.html",
    "ahillovo-suhozhilie.html",
    "apple-watch-cardio-fitness.html",
    "apple-watch-training-load.html",
    "apple-watch-vitals.html",
    "balans-kontakta-nog.html",
    "belok-posle-trenirovki.html",
    "coros-base-fitness.html",
    "coros-evolab.html",
    "coros-marathon-level.html",
    "coros-recovery-timer.html",
    "coros-running-fitness.html",
    "coros-training-load.html",
    "dlina-shaga.html",
    "dolg-sna.html",
    "glubokiy-son-i-vosstanovlenie.html",
    "hammerhead-karoo.html",
    "izmeriteli-moshchnosti.html",
    "kak-merit-hrv-pravilno.html",
    "karbonovye-krossovki.html",
    "kholodovye-vanny.html",
    "kolco-ili-chasy.html",
    "koleno-beguna.html",
    "kompressionnaya-odezhda.html",
    "naklon-korpusa-v-bege.html",
    "oura-readiness.html",
    "piramidalnaya-model.html",
    "polar-fitness-test.html",
    "polar-nightly-recharge.html",
    "polar-recovery-pro.html",
    "polar-running-index.html",
    "polar-sleep-plus-stages.html",
    "polar-training-load-pro.html",
    "polyarizovannye-trenirovki.html",
    "postanovka-stopy.html",
    "probuzhdeniya-za-noch.html",
    "rabota-ruk-v-bege.html",
    "ritm-dyhaniya-v-bege.html",
    "rmssd-i-drugie-metriki-hrv.html",
    "sauna-i-vynoslivost.html",
    "shiny-goleni.html",
    "suunto-body-resources.html",
    "suunto-progress-i-epoc.html",
    "suunto-training-stress-score.html",
    "teyper-pered-startom.html",
    "uglevodnaya-zagruzka.html",
    "uglevodnoe-okno.html",
    "vertikalnoe-kolebanie.html",
    "vertikalnoe-otnoshenie.html",
    "vremya-kontakta-s-zemlyoy.html",
    "wahoo-elemnt-i-dannye.html",
    "whoop-strain-i-recovery.html",
] + sorted(
    str(p.relative_to(ROOT))
    for d in ("garmin", "en/garmin", "calc", "en/calc", "how")
    if (ROOT / d).is_dir()
    for p in (ROOT / d).glob("*.html")
    if p.name != "index.html"
)
# Страницы с ценами в разметке.
PRICE_PAGES = ["tarify.html", "en/pricing.html"]
# Адрес в карте сайта → файл, который по нему отдаётся. Pages уводит
# `/tarify.html` на `/tarify`, поэтому в карте стоит адрес без расширения,
# а на диске лежит файл с ним.
SITEMAP_FILES = {
    "https://fizkult.ai/strava-relative-effort": "strava-relative-effort.html",
    "https://fizkult.ai/strava-fitness-freshness": "strava-fitness-freshness.html",
    "https://fizkult.ai/strava-gap": "strava-gap.html",
    "https://fizkult.ai/fitbit-readiness-score": "fitbit-readiness-score.html",
    "https://fizkult.ai/fitbit-sleep-score": "fitbit-sleep-score.html",
    "https://fizkult.ai/fitbit-active-zone-minutes": "fitbit-active-zone-minutes.html",
    "https://fizkult.ai/samsung-energy-score": "samsung-energy-score.html",
    "https://fizkult.ai/fizkult-dlya-trenera": "fizkult-dlya-trenera.html",
    "https://fizkult.ai/en/apple-watch-vo2-max": "en/apple-watch-vo2-max.html",
    "https://fizkult.ai/en/apple-watch-training-load": "en/apple-watch-training-load.html",
    "https://fizkult.ai/en/apple-watch-vitals": "en/apple-watch-vitals.html",
    "https://fizkult.ai/en/coros-training-status": "en/coros-training-status.html",
    "https://fizkult.ai/en/coros-evolab": "en/coros-evolab.html",
    "https://fizkult.ai/en/coros-marathon-level": "en/coros-marathon-level.html",
    "https://fizkult.ai/en/coros-recovery-timer": "en/coros-recovery-timer.html",
    "https://fizkult.ai/en/coros-running-fitness-vo2max": "en/coros-running-fitness-vo2max.html",
    "https://fizkult.ai/en/coros-weekly-training-load": "en/coros-weekly-training-load.html",
    "https://fizkult.ai/en/hammerhead-karoo": "en/hammerhead-karoo.html",
    "https://fizkult.ai/en/power-meters": "en/power-meters.html",
    "https://fizkult.ai/en/hrv-measurement-protocol": "en/hrv-measurement-protocol.html",
    "https://fizkult.ai/en/carbon-plated-shoes": "en/carbon-plated-shoes.html",
    "https://fizkult.ai/en/cold-water-immersion": "en/cold-water-immersion.html",
    "https://fizkult.ai/en/ring-or-watch": "en/ring-or-watch.html",
    "https://fizkult.ai/en/oura-readiness-score": "en/oura-readiness-score.html",
    "https://fizkult.ai/en/polar-fitness-test": "en/polar-fitness-test.html",
    "https://fizkult.ai/en/polar-nightly-recharge": "en/polar-nightly-recharge.html",
    "https://fizkult.ai/en/polar-orthostatic-test": "en/polar-orthostatic-test.html",
    "https://fizkult.ai/en/polar-running-index": "en/polar-running-index.html",
    "https://fizkult.ai/en/polar-sleep-score": "en/polar-sleep-score.html",
    "https://fizkult.ai/en/polar-training-load-pro": "en/polar-training-load-pro.html",
    "https://fizkult.ai/en/rmssd-vs-sdnn": "en/rmssd-vs-sdnn.html",
    "https://fizkult.ai/en/sauna-and-endurance": "en/sauna-and-endurance.html",
    "https://fizkult.ai/en/suunto-resources": "en/suunto-resources.html",
    "https://fizkult.ai/en/suunto-epoc-training-effect": "en/suunto-epoc-training-effect.html",
    "https://fizkult.ai/en/suunto-tss-and-form": "en/suunto-tss-and-form.html",
    "https://fizkult.ai/en/wahoo-elemnt-data": "en/wahoo-elemnt-data.html",
    "https://fizkult.ai/en/whoop-strain-and-recovery": "en/whoop-strain-and-recovery.html",
    "https://fizkult.ai/clubs/": "clubs/index.html",
    "https://fizkult.ai/en/clubs/": "en/clubs/index.html",
    "https://fizkult.ai/": "index.html",
    "https://fizkult.ai/how/": "how/index.html",
    "https://fizkult.ai/en/how/": "en/how/index.html",
    "https://fizkult.ai/tarify": "tarify.html",
    "https://fizkult.ai/plans": "plans.html",
    "https://fizkult.ai/ai-trener-po-begu": "ai-trener-po-begu.html",
    "https://fizkult.ai/onlajn-trener": "onlajn-trener.html",
    "https://fizkult.ai/velotrenirovki": "velotrenirovki.html",
    "https://fizkult.ai/analiz-trenirovki": "analiz-trenirovki.html",
    "https://fizkult.ai/beg-s-nulya": "beg-s-nulya.html",
    "https://fizkult.ai/podgotovka-k-polumarafonu": "podgotovka-k-polumarafonu.html",
    "https://fizkult.ai/sportivnye-chasy": "sportivnye-chasy.html",
    "https://fizkult.ai/chasy-kakie-dannye-otdayut": "chasy-kakie-dannye-otdayut.html",
    "https://fizkult.ai/son-i-trenirovki": "son-i-trenirovki.html",
    "https://fizkult.ai/chto-chasy-znayut-o-sne": "chto-chasy-znayut-o-sne.html",
    "https://fizkult.ai/tochnost-gps-v-chasah": "tochnost-gps-v-chasah.html",
    "https://fizkult.ai/odna-probezhka-raznye-chisla": "odna-probezhka-raznye-chisla.html",
    "https://fizkult.ai/variabelnost-pulsa": "variabelnost-pulsa.html",
    "https://fizkult.ai/chasy-stress": "chasy-stress.html",
    "https://fizkult.ai/puls-pokoya": "puls-pokoya.html",
    "https://fizkult.ai/kalorii-na-trenirovke": "kalorii-na-trenirovke.html",
    "https://fizkult.ai/porog-laktata": "porog-laktata.html",
    "https://fizkult.ai/gotovnost-k-trenirovke": "gotovnost-k-trenirovke.html",
    "https://fizkult.ai/dreif-pulsa": "dreif-pulsa.html",
    "https://fizkult.ai/maksimalnyj-puls": "maksimalnyj-puls.html",
    "https://fizkult.ai/aerobnaya-baza": "aerobnaya-baza.html",
    "https://fizkult.ai/razgruzochnaya-nedelya": "razgruzochnaya-nedelya.html",
    "https://fizkult.ai/rost-nedelnogo-obema": "rost-nedelnogo-obema.html",
    "https://fizkult.ai/beg-5-km": "beg-5-km.html",
    "https://fizkult.ai/podgotovka-k-marafonu": "podgotovka-k-marafonu.html",
    "https://fizkult.ai/polya-trenirovki-v-chasah": "polya-trenirovki-v-chasah.html",
    "https://fizkult.ai/apple-watch-dlya-bega": "apple-watch-dlya-bega.html",
    "https://fizkult.ai/puls-zapyastie-ili-nagrudnyj": "puls-zapyastie-ili-nagrudnyj.html",
    "https://fizkult.ai/garmin-connect": "garmin-connect.html",
    "https://fizkult.ai/trenirovki-po-pulsu": "trenirovki-po-pulsu.html",
    "https://fizkult.ai/trenirovki-po-plavaniyu": "trenirovki-po-plavaniyu.html",
    "https://fizkult.ai/trener-v-telegram": "trener-v-telegram.html",
    "https://fizkult.ai/dnevnik-trenirovok": "dnevnik-trenirovok.html",
    "https://fizkult.ai/silovye-trenirovki": "silovye-trenirovki.html",
    "https://fizkult.ai/beg-10-km": "beg-10-km.html",
    "https://fizkult.ai/forma-i-ustalost": "forma-i-ustalost.html",
    "https://fizkult.ai/kak-sostavit-plan-trenirovok": "kak-sostavit-plan-trenirovok.html",
    "https://fizkult.ai/trenirovki-zimoj": "trenirovki-zimoj.html",
    "https://fizkult.ai/vosstanovlenie-posle-trenirovki": "vosstanovlenie-posle-trenirovki.html",
    "https://fizkult.ai/zwift": "zwift.html",
    "https://fizkult.ai/zwift-vatty-i-stanok": "zwift-vatty-i-stanok.html",
    "https://fizkult.ai/plavanie-na-otkrytoy-vode": "plavanie-na-otkrytoy-vode.html",
    "https://fizkult.ai/ahillovo-suhozhilie": "ahillovo-suhozhilie.html",
    "https://fizkult.ai/apple-watch-cardio-fitness": "apple-watch-cardio-fitness.html",
    "https://fizkult.ai/apple-watch-training-load": "apple-watch-training-load.html",
    "https://fizkult.ai/apple-watch-vitals": "apple-watch-vitals.html",
    "https://fizkult.ai/balans-kontakta-nog": "balans-kontakta-nog.html",
    "https://fizkult.ai/belok-posle-trenirovki": "belok-posle-trenirovki.html",
    "https://fizkult.ai/coros-base-fitness": "coros-base-fitness.html",
    "https://fizkult.ai/coros-evolab": "coros-evolab.html",
    "https://fizkult.ai/coros-marathon-level": "coros-marathon-level.html",
    "https://fizkult.ai/coros-recovery-timer": "coros-recovery-timer.html",
    "https://fizkult.ai/coros-running-fitness": "coros-running-fitness.html",
    "https://fizkult.ai/coros-training-load": "coros-training-load.html",
    "https://fizkult.ai/dlina-shaga": "dlina-shaga.html",
    "https://fizkult.ai/dolg-sna": "dolg-sna.html",
    "https://fizkult.ai/glubokiy-son-i-vosstanovlenie": "glubokiy-son-i-vosstanovlenie.html",
    "https://fizkult.ai/hammerhead-karoo": "hammerhead-karoo.html",
    "https://fizkult.ai/izmeriteli-moshchnosti": "izmeriteli-moshchnosti.html",
    "https://fizkult.ai/kak-merit-hrv-pravilno": "kak-merit-hrv-pravilno.html",
    "https://fizkult.ai/karbonovye-krossovki": "karbonovye-krossovki.html",
    "https://fizkult.ai/kholodovye-vanny": "kholodovye-vanny.html",
    "https://fizkult.ai/kolco-ili-chasy": "kolco-ili-chasy.html",
    "https://fizkult.ai/koleno-beguna": "koleno-beguna.html",
    "https://fizkult.ai/kompressionnaya-odezhda": "kompressionnaya-odezhda.html",
    "https://fizkult.ai/naklon-korpusa-v-bege": "naklon-korpusa-v-bege.html",
    "https://fizkult.ai/oura-readiness": "oura-readiness.html",
    "https://fizkult.ai/piramidalnaya-model": "piramidalnaya-model.html",
    "https://fizkult.ai/polar-fitness-test": "polar-fitness-test.html",
    "https://fizkult.ai/polar-nightly-recharge": "polar-nightly-recharge.html",
    "https://fizkult.ai/polar-recovery-pro": "polar-recovery-pro.html",
    "https://fizkult.ai/polar-running-index": "polar-running-index.html",
    "https://fizkult.ai/polar-sleep-plus-stages": "polar-sleep-plus-stages.html",
    "https://fizkult.ai/polar-training-load-pro": "polar-training-load-pro.html",
    "https://fizkult.ai/polyarizovannye-trenirovki": "polyarizovannye-trenirovki.html",
    "https://fizkult.ai/postanovka-stopy": "postanovka-stopy.html",
    "https://fizkult.ai/probuzhdeniya-za-noch": "probuzhdeniya-za-noch.html",
    "https://fizkult.ai/rabota-ruk-v-bege": "rabota-ruk-v-bege.html",
    "https://fizkult.ai/ritm-dyhaniya-v-bege": "ritm-dyhaniya-v-bege.html",
    "https://fizkult.ai/rmssd-i-drugie-metriki-hrv": "rmssd-i-drugie-metriki-hrv.html",
    "https://fizkult.ai/sauna-i-vynoslivost": "sauna-i-vynoslivost.html",
    "https://fizkult.ai/shiny-goleni": "shiny-goleni.html",
    "https://fizkult.ai/suunto-body-resources": "suunto-body-resources.html",
    "https://fizkult.ai/suunto-progress-i-epoc": "suunto-progress-i-epoc.html",
    "https://fizkult.ai/suunto-training-stress-score": "suunto-training-stress-score.html",
    "https://fizkult.ai/teyper-pered-startom": "teyper-pered-startom.html",
    "https://fizkult.ai/uglevodnaya-zagruzka": "uglevodnaya-zagruzka.html",
    "https://fizkult.ai/uglevodnoe-okno": "uglevodnoe-okno.html",
    "https://fizkult.ai/vertikalnoe-kolebanie": "vertikalnoe-kolebanie.html",
    "https://fizkult.ai/vertikalnoe-otnoshenie": "vertikalnoe-otnoshenie.html",
    "https://fizkult.ai/vremya-kontakta-s-zemlyoy": "vremya-kontakta-s-zemlyoy.html",
    "https://fizkult.ai/wahoo-elemnt-i-dannye": "wahoo-elemnt-i-dannye.html",
    "https://fizkult.ai/whoop-strain-i-recovery": "whoop-strain-i-recovery.html",
    "https://fizkult.ai/dlinnaya-probezhka": "dlinnaya-probezhka.html",
    "https://fizkult.ai/intervalnye-trenirovki-beg": "intervalnye-trenirovki-beg.html",
    "https://fizkult.ai/tempovyj-beg": "tempovyj-beg.html",
    "https://fizkult.ai/kadens-v-bege": "kadens-v-bege.html",
    "https://fizkult.ai/vosstanovitelnyj-beg": "vosstanovitelnyj-beg.html",
    "https://fizkult.ai/beg-v-zharu": "beg-v-zharu.html",
    "https://fizkult.ai/zhivoj-trener-i-ii-trener": "zhivoj-trener-i-ii-trener.html",
    "https://fizkult.ai/sertifikat-trenera": "sertifikat-trenera.html",
    "https://fizkult.ai/professiya-onlajn-trener": "professiya-onlajn-trener.html",
    "https://fizkult.ai/trener-i-gruppa": "trener-i-gruppa.html",
    "https://fizkult.ai/intervaly-na-velosipede": "intervaly-na-velosipede.html",
    "https://fizkult.ai/zony-moshchnosti": "zony-moshchnosti.html",
    "https://fizkult.ai/razminka-i-zaminka": "razminka-i-zaminka.html",
    "https://fizkult.ai/ftp-test": "ftp-test.html",
    "https://fizkult.ai/dlinnaya-velopoezdka": "dlinnaya-velopoezdka.html",
    "https://fizkult.ai/pervyj-triatlon": "pervyj-triatlon.html",
    "https://fizkult.ai/brik-trenirovki": "brik-trenirovki.html",
    "https://fizkult.ai/zapis-plavaniya-v-basseyne": "zapis-plavaniya-v-basseyne.html",
    "https://fizkult.ai/oferta": "oferta.html",
    "https://fizkult.ai/privacy": "privacy.html",
    "https://fizkult.ai/en/": "en/index.html",
    "https://fizkult.ai/en/pricing": "en/pricing.html",
    "https://fizkult.ai/en/privacy": "en/privacy.html",
    "https://fizkult.ai/en/terms": "en/terms.html",
    "https://fizkult.ai/garmin/": "garmin/index.html",
    "https://fizkult.ai/garmin/training-effect": "garmin/training-effect.html",
    "https://fizkult.ai/garmin/sleep-score": "garmin/sleep-score.html",
    "https://fizkult.ai/garmin/vo2max": "garmin/vo2max.html",
    "https://fizkult.ai/garmin/training-status": "garmin/training-status.html",
    "https://fizkult.ai/garmin/body-battery": "garmin/body-battery.html",
    "https://fizkult.ai/garmin/stress": "garmin/stress.html",
    "https://fizkult.ai/garmin/training-readiness": "garmin/training-readiness.html",
    "https://fizkult.ai/garmin/recovery-time": "garmin/recovery-time.html",
    "https://fizkult.ai/garmin/green-light-hrv": "garmin/green-light-hrv.html",
    "https://fizkult.ai/garmin/hrv-status": "garmin/hrv-status.html",
    "https://fizkult.ai/garmin/training-load": "garmin/training-load.html",
    "https://fizkult.ai/garmin/race-predictor": "garmin/race-predictor.html",
    "https://fizkult.ai/garmin/lactate-threshold": "garmin/lactate-threshold.html",
    "https://fizkult.ai/garmin/fitness-age": "garmin/fitness-age.html",
    "https://fizkult.ai/garmin/pulse-ox": "garmin/pulse-ox.html",
    "https://fizkult.ai/garmin/track-run": "garmin/track-run.html",
    "https://fizkult.ai/garmin/satiq-gps": "garmin/satiq-gps.html",
    "https://fizkult.ai/garmin/workout-execution-score": "garmin/workout-execution-score.html",
    "https://fizkult.ai/garmin/heat-altitude-acclimation": "garmin/heat-altitude-acclimation.html",
    "https://fizkult.ai/garmin/power-curve": "garmin/power-curve.html",
    "https://fizkult.ai/garmin/morning-evening-report": "garmin/morning-evening-report.html",
    "https://fizkult.ai/garmin/recovery-heart-rate": "garmin/recovery-heart-rate.html",
    "https://fizkult.ai/garmin/swolf": "garmin/swolf.html",
    "https://fizkult.ai/garmin/intensity-minutes": "garmin/intensity-minutes.html",
    "https://fizkult.ai/garmin/daily-suggested-workouts": "garmin/daily-suggested-workouts.html",
    "https://fizkult.ai/garmin/pacepro": "garmin/pacepro.html",
    "https://fizkult.ai/garmin/critical-swim-speed": "garmin/critical-swim-speed.html",
    "https://fizkult.ai/garmin/cycling-ability": "garmin/cycling-ability.html",
    "https://fizkult.ai/garmin/running-economy": "garmin/running-economy.html",
    "https://fizkult.ai/garmin/sleep-coach": "garmin/sleep-coach.html",
    "https://fizkult.ai/garmin/stamina": "garmin/stamina.html",
    "https://fizkult.ai/garmin/power-guide": "garmin/power-guide.html",
    "https://fizkult.ai/garmin/running-tolerance": "garmin/running-tolerance.html",
    "https://fizkult.ai/garmin/ftp": "garmin/ftp.html",
    "https://fizkult.ai/garmin/performance-condition": "garmin/performance-condition.html",
    "https://fizkult.ai/garmin/why-metric-missing": "garmin/why-metric-missing.html",
    "https://fizkult.ai/garmin/running-dynamics": "garmin/running-dynamics.html",
    "https://fizkult.ai/garmin/running-power": "garmin/running-power.html",
    "https://fizkult.ai/garmin/endurance-hill-score": "garmin/endurance-hill-score.html",
    "https://fizkult.ai/garmin/climbpro": "garmin/climbpro.html",
    "https://fizkult.ai/garmin/cycling-dynamics": "garmin/cycling-dynamics.html",
    "https://fizkult.ai/garmin/chest-strap": "garmin/chest-strap.html",
    "https://fizkult.ai/garmin/index-sleep-monitor-and-scales": "garmin/index-sleep-monitor-and-scales.html",
    "https://fizkult.ai/en/garmin/": "en/garmin/index.html",
    "https://fizkult.ai/en/garmin/body-battery": "en/garmin/body-battery.html",
    "https://fizkult.ai/en/garmin/stress": "en/garmin/stress.html",
    "https://fizkult.ai/en/garmin/training-readiness": "en/garmin/training-readiness.html",
    "https://fizkult.ai/en/garmin/vo2max": "en/garmin/vo2max.html",
    "https://fizkult.ai/en/garmin/sleep-score": "en/garmin/sleep-score.html",
    "https://fizkult.ai/en/garmin/training-status": "en/garmin/training-status.html",
    "https://fizkult.ai/en/garmin/training-effect": "en/garmin/training-effect.html",
    "https://fizkult.ai/en/garmin/recovery-time": "en/garmin/recovery-time.html",
    "https://fizkult.ai/en/garmin/green-light-hrv": "en/garmin/green-light-hrv.html",
    "https://fizkult.ai/en/garmin/hrv-status": "en/garmin/hrv-status.html",
    "https://fizkult.ai/en/garmin/training-load": "en/garmin/training-load.html",
    "https://fizkult.ai/en/garmin/race-predictor": "en/garmin/race-predictor.html",
    "https://fizkult.ai/en/garmin/lactate-threshold": "en/garmin/lactate-threshold.html",
    "https://fizkult.ai/en/garmin/fitness-age": "en/garmin/fitness-age.html",
    "https://fizkult.ai/en/garmin/pulse-ox": "en/garmin/pulse-ox.html",
    "https://fizkult.ai/en/garmin/track-run": "en/garmin/track-run.html",
    "https://fizkult.ai/en/garmin/satiq-gps": "en/garmin/satiq-gps.html",
    "https://fizkult.ai/en/garmin/workout-execution-score": "en/garmin/workout-execution-score.html",
    "https://fizkult.ai/en/garmin/heat-altitude-acclimation": "en/garmin/heat-altitude-acclimation.html",
    "https://fizkult.ai/en/garmin/power-curve": "en/garmin/power-curve.html",
    "https://fizkult.ai/en/garmin/morning-evening-report": "en/garmin/morning-evening-report.html",
    "https://fizkult.ai/en/garmin/recovery-heart-rate": "en/garmin/recovery-heart-rate.html",
    "https://fizkult.ai/en/garmin/swolf": "en/garmin/swolf.html",
    "https://fizkult.ai/en/garmin/intensity-minutes": "en/garmin/intensity-minutes.html",
    "https://fizkult.ai/en/garmin/daily-suggested-workouts": "en/garmin/daily-suggested-workouts.html",
    "https://fizkult.ai/en/garmin/pacepro": "en/garmin/pacepro.html",
    "https://fizkult.ai/en/garmin/critical-swim-speed": "en/garmin/critical-swim-speed.html",
    "https://fizkult.ai/en/garmin/cycling-ability": "en/garmin/cycling-ability.html",
    "https://fizkult.ai/en/garmin/running-economy": "en/garmin/running-economy.html",
    "https://fizkult.ai/en/garmin/sleep-coach": "en/garmin/sleep-coach.html",
    "https://fizkult.ai/en/garmin/stamina": "en/garmin/stamina.html",
    "https://fizkult.ai/en/garmin/power-guide": "en/garmin/power-guide.html",
    "https://fizkult.ai/en/garmin/running-tolerance": "en/garmin/running-tolerance.html",
    "https://fizkult.ai/en/garmin/ftp": "en/garmin/ftp.html",
    "https://fizkult.ai/en/garmin/performance-condition": "en/garmin/performance-condition.html",
    "https://fizkult.ai/en/garmin/why-metric-missing": "en/garmin/why-metric-missing.html",
    "https://fizkult.ai/en/garmin/running-dynamics": "en/garmin/running-dynamics.html",
    "https://fizkult.ai/en/garmin/running-power": "en/garmin/running-power.html",
    "https://fizkult.ai/en/garmin/endurance-hill-score": "en/garmin/endurance-hill-score.html",
    "https://fizkult.ai/en/garmin/climbpro": "en/garmin/climbpro.html",
    "https://fizkult.ai/en/garmin/cycling-dynamics": "en/garmin/cycling-dynamics.html",
    "https://fizkult.ai/en/garmin/chest-strap": "en/garmin/chest-strap.html",
    "https://fizkult.ai/en/garmin/index-sleep-monitor-and-scales": "en/garmin/index-sleep-monitor-and-scales.html",
    "https://fizkult.ai/how/google-health": "how/google-health.html",
    "https://fizkult.ai/how/garmin-workouts": "how/garmin-workouts.html",
    "https://fizkult.ai/how/start": "how/start.html",
    "https://fizkult.ai/how/club": "how/club.html",
    "https://fizkult.ai/how/trener": "how/trener.html",
    "https://fizkult.ai/calc/": "calc/index.html",
    "https://fizkult.ai/en/calc/": "en/calc/index.html",
    "https://fizkult.ai/calc/power-zones": "calc/power-zones.html",
    "https://fizkult.ai/calc/swim-pace": "calc/swim-pace.html",
    "https://fizkult.ai/en/calc/power-zones": "en/calc/power-zones.html",
    "https://fizkult.ai/en/calc/swim-pace": "en/calc/swim-pace.html",
    "https://fizkult.ai/calc/pace": "calc/pace.html",
    "https://fizkult.ai/en/calc/pace": "en/calc/pace.html",
    "https://fizkult.ai/calc/predict": "calc/predict.html",
    "https://fizkult.ai/en/calc/predict": "en/calc/predict.html",
    "https://fizkult.ai/calc/hr-zones": "calc/hr-zones.html",
    "https://fizkult.ai/en/calc/hr-zones": "en/calc/hr-zones.html",
    "https://fizkult.ai/calc/bmi": "calc/bmi.html",
    "https://fizkult.ai/en/calc/bmi": "en/calc/bmi.html",
}

# Страницы, которые сверяются на canonical/noindex: корень, английская версия
# и разборы. Каталог `drafts/` сюда не входит — он закрыт редиректом.
PAGE_GLOBS = [
    "clubs/*.html",
    "en/clubs/*.html",
    "*.html",
    "en/*.html",
    "garmin/*.html",
    "en/garmin/*.html",
    "calc/*.html",
    "en/calc/*.html",
    "how/*.html",
]


def nodes(text: str) -> list[dict]:
    """Все узлы разметки страницы, развёрнутые из @graph."""
    out: list[dict] = []
    for raw in LDJSON.findall(text):
        data = json.loads(raw)
        out += data.get("@graph", [data])
    return out


def visible_faq(text: str) -> list[tuple[str, str]]:
    """Вопросы и ответы так, как их читает человек: без тегов и ссылок."""
    section = re.search(r'<section id="faq">.*?</section>', text, re.S)
    if not section:
        return visible_faq_article(text)
    t = re.sub(r"<a [^>]*>", "", section.group()).replace("</a>", "")
    t = re.sub(r"</?b>", "", t)
    pairs = []
    for d in re.findall(r"<details>(.*?)</details>", t, re.S):
        q = re.sub(r"\s+", " ", re.search(r"<summary>(.*?)<span", d, re.S).group(1)).strip()
        ps = [re.sub(r"\s+", " ", x).strip() for x in re.findall(r"<p>(.*?)</p>", d, re.S)]
        pairs.append((q, " ".join(ps)))
    return pairs


def visible_faq_article(text: str) -> list[tuple[str, str]]:
    """То же для разборов: заголовок вопросов и абзацы `<b>…</b><br>…`.

    Секция кончается следующим `<h2>`. Пара собирается только из абзаца,
    который начинается жирным вопросом, — остальные абзацы внутри секции
    (если появятся) в разметку не попадают и здесь тоже не считаются.

    Заголовок ищется на обоих языках. До 21.11.2026 здесь стояло только
    русское «Частые вопросы», и английский разбор молча отдавал ноль
    вопросов — то есть сверка FAQ на нём не делалась вовсе, хотя сторож
    показывал зелёный по остальным страницам.
    """
    start = re.search(r"<h2>\s*(?:Частые вопросы|Frequently asked questions)\s*</h2>", text)
    if not start:
        return []
    rest = text[start.end():]
    end = re.search(r"<h2", rest)
    block = rest[: end.start()] if end else rest
    block = re.sub(r"<a [^>]*>", "", block).replace("</a>", "")
    pairs = []
    for p in re.findall(r"<p>(.*?)</p>", block, re.S):
        m = re.match(r"\s*<b>(.*?)</b>\s*<br>\s*(.*)", p, re.S)
        if not m:
            continue
        q = re.sub(r"\s+", " ", m.group(1)).strip()
        a = re.sub(r"\s+", " ", re.sub(r"</?b>", "", m.group(2))).strip()
        pairs.append((q, a))
    return pairs


def prices(node: dict) -> list[tuple[str, str]]:
    """Пары (имя предложения, цена) из AggregateOffer."""
    offers = node.get("offers", {})
    out = []
    for o in offers.get("offers", []):
        out.append((o.get("name", "без имени"), str(o["price"])))
    for key in ("lowPrice", "highPrice"):
        if key in offers:
            out.append((key, str(offers[key])))
    return out


def on_page(price: str, text: str) -> bool:
    """Цена названа на странице.

    В вёрстке тысячи разбиты неразрывным пробелом («4 990 ₽»), а в разметке
    цена пишется подряд («4990») — требование schema.org. Поэтому ищем оба
    написания, иначе сторож краснел бы на верной странице.
    """
    forms = [price]
    if len(price) > 3:
        head, tail = price[:-3], price[-3:]
        forms += [f"{head} {tail}", f"{head}&nbsp;{tail}", f"{head} {tail}"]
    return any(f in text for f in forms)



def check_garmin_catalog(sitemap, problems: list[str]) -> None:
    domain = "https://fizkult.ai"
    namespace = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
    alternate = "{http://www.w3.org/1999/xhtml}link"
    sitemap_links = {
        entry.findtext(f"{namespace}loc"): {
            link.get("hreflang"): link.get("href") for link in entry.findall(alternate)
        }
        for entry in sitemap.findall(f"{namespace}url")
    }
    llms = (ROOT / "llms.txt").read_text(encoding="utf-8")

    for lang, route in (("ru", "/garmin/"), ("en", "/en/garmin/")):
        folder = ROOT / route.lstrip("/")
        hub = (folder / "index.html").read_text(encoding="utf-8")
        hub_links = [
            domain + url
            for url in re.findall(r'<h2><a href="(/(?:en/)?garmin/[^/"]+)">', hub)
        ]
        collection = next((n for n in nodes(hub) if n.get("@type") == "CollectionPage"), {})
        hub_articles = [item.get("url") for item in collection.get("hasPart", [])]
        expected_hub_urls = set()
        for page in sorted(folder.glob("*.html")):
            if page.name == "index.html":
                continue
            url = domain + route + page.stem
            expected_hub_urls.add(url)
            alternate_ru = domain + "/garmin/" + page.stem
            alternate_en = domain + "/en/garmin/" + page.stem
            expected = {"ru": alternate_ru, "en": alternate_en, "x-default": alternate_ru}
            if sitemap_links.get(url) != expected or not all(link in sitemap_links for link in expected.values()):
                problems.append(f"{url}: в sitemap нет взаимных языковых ссылок")
            if llms.count(f"]({url})") != 1:
                problems.append(f"{url}: в llms.txt нужна одна ссылка на статью")
            graph = {n.get("@type"): n for n in nodes(page.read_text(encoding="utf-8"))}
            article = graph.get("Article", {})
            entity = article.get("mainEntityOfPage")
            if isinstance(entity, dict):
                entity = entity.get("@id")
            if article.get("inLanguage") != lang or entity != url:
                problems.append(f"{url}: в Article расходятся адрес или язык")
            crumbs = graph.get("BreadcrumbList", {}).get("itemListElement", [])
            if not crumbs or crumbs[-1].get("item") != url:
                problems.append(f"{url}: в BreadcrumbList нет адреса статьи")
        if hub_articles != hub_links or len(hub_links) != len(expected_hub_urls) or set(hub_links) != expected_hub_urls:
            problems.append(f"{route}: карточки и разметка оглавления должны перечислять все статьи в одном порядке")


def main() -> int:
    problems: list[str] = []

    for rel in FAQ_PAGES:
        text = (ROOT / rel).read_text(encoding="utf-8")
        # Сверять надо то, что человек читает, а не то, как это записано в
        # файле: в разметке страницы амперсанд обязан быть «&amp;», в JSON-LD
        # он после разбора уже «&». Без снятия подстановок пара расходилась бы
        # на ровном месте — поймано 22.11.2026 на названии журнала
        # «The Lancet Diabetes & Endocrinology».
        page = [(unescape(q), unescape(a)) for q, a in visible_faq(text)]
        marked: list[tuple[str, str]] = []
        for n in nodes(text):
            if n.get("@type") == "FAQPage":
                marked = [
                    (q["name"], q["acceptedAnswer"]["text"]) for q in n["mainEntity"]
                ]
        if not marked:
            problems.append(f"{rel}: на странице есть вопросы, а разметки FAQPage нет")
            continue
        if len(page) != len(marked):
            problems.append(
                f"{rel}: вопросов на странице {len(page)}, в разметке {len(marked)}"
            )
        for (q1, a1), (q2, a2) in zip(page, marked):
            if q1 != q2:
                problems.append(f"{rel}: вопрос разошёлся — {q1!r} против {q2!r}")
            elif a1 != a2:
                problems.append(f"{rel}: ответ разошёлся у вопроса {q1!r}")

    for rel in PRICE_PAGES:
        text = (ROOT / rel).read_text(encoding="utf-8")
        found = False
        for n in nodes(text):
            if n.get("@type") != "SoftwareApplication":
                continue
            found = True
            for name, price in prices(n):
                if not on_page(price, text):
                    problems.append(
                        f"{rel}: цена {price} из разметки ({name}) на самой странице "
                        "не названа — значит либо разметка протухла, либо карточку "
                        "убрали и забыли про шапку"
                    )
        if not found:
            problems.append(f"{rel}: нет разметки SoftwareApplication с ценами")

    sitemap = ET.parse(ROOT / "sitemap.xml").getroot()
    check_garmin_catalog(sitemap, problems)
    ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
    listed = [u.findtext(f"{ns}loc") for u in sitemap.findall(f"{ns}url")]

    for loc in listed:
        rel = SITEMAP_FILES.get(loc)
        if rel is None:
            if loc.endswith(".pdf"):
                path = ROOT / loc.removeprefix("https://fizkult.ai/")
                if not path.exists():
                    problems.append(f"карта сайта: файла {loc} нет в репозитории")
                continue
            problems.append(
                f"карта сайта: адрес {loc} не привязан к файлу — допиши строку в "
                "SITEMAP_FILES этого скрипта"
            )
            continue
        text = (ROOT / rel).read_text(encoding="utf-8")
        canon = re.search(r'<link rel="canonical" href="([^"]+)"', text)
        if not canon:
            problems.append(f"{rel}: адрес в карте сайта есть, canonical в шапке нет")
        elif canon.group(1) != loc:
            problems.append(
                f"{rel}: canonical ведёт на {canon.group(1)}, а в карте сайта {loc}"
            )
        if re.search(r'<meta name="robots" content="[^"]*noindex', text):
            problems.append(f"{rel}: закрыт noindex, но стоит в карте сайта")

    # У PDF нет шапки, в которую можно положить `canonical`, — есть только
    # заголовок ответа. Если тот же текст лежит ещё и страницей, без этой
    # строки две версии одного разбора конкурируют в выдаче друг с другом.
    headers = (ROOT / "_headers").read_text(encoding="utf-8")
    # 24.12.2026 маска расширена с `garmin/*.pdf` до всех PDF репозитория:
    # английские разборы `en/garmin/*.pdf` не проверялись ни разу, а гайд
    # «Сон и тренировки» лежит файлом в корне. Правило одно для всех: PDF
    # рядом со страницей того же текста обязан нести заголовок на неё.
    for pdf in sorted(ROOT.rglob("*.pdf")):
        if ".git" in pdf.parts:
            continue
        addr = "/" + str(pdf.relative_to(ROOT))
        block = re.search(rf"^{re.escape(addr)}$(.*?)(?=^\S|\Z)", headers, re.M | re.S)
        if not block or "rel=\"canonical\"" not in block.group(1):
            problems.append(
                f"{addr}: PDF лежит рядом со страницей того же разбора, а "
                "строки `Link: rel=\"canonical\"` в `_headers` у него нет"
            )

    # Файлы подтверждения прав в панелях вебмастеров — не страницы, а
    # токены: их содержимое задано панелью побайтно, и дописать туда
    # canonical или noindex значит рисковать самим подтверждением. Робот
    # панели читает их по прямому адресу, в выдачу они не попадают, потому
    # что на них ниоткуда не ведёт ссылка. Файл добавляется сюда ровно
    # тогда, когда его присылает панель, — списком, а не маской: маска
    # `yandex_*` однажды накроет настоящую страницу.
    SERVICE_FILES = {"yandex_fa413c079ba916e2.html"}

    for path in sorted(sum((list(ROOT.glob(g)) for g in PAGE_GLOBS), [])):
        rel = str(path.relative_to(ROOT))
        if rel in SERVICE_FILES:
            continue
        text = path.read_text(encoding="utf-8")
        for raw in LDJSON.findall(text):
            try:
                json.loads(raw)
            except json.JSONDecodeError as e:
                problems.append(f"{rel}: блок ld+json не разбирается как JSON — {e}")
        has_canon = '<link rel="canonical"' in text
        noindex = re.search(r'<meta name="robots" content="[^"]*noindex', text)
        if not has_canon and not noindex:
            problems.append(
                f"{rel}: ни canonical, ни noindex — страница публична и ни за что "
                "не отвечает"
            )

    # Показанное в демонстрации число обязано помещаться в формулу продукта.
    #
    # Заведено 31.12.2026, после второго случая за двое суток. 30.12 таблица
    # зон мощности разошлась с продуктом на два ватта: считали руками с
    # округлением вниз, продукт округляет вверх. 31.12 экономичность бега
    # оказалась напечатана тремя порядками на трёх английских страницах —
    # 1.3, 11.4 и 118.4 метра в минуту на удар, — и два числа из трёх не
    # просто неверны, а невозможны: 11.4 требует темпа 35 с/км, 118.4 —
    # скорости около звуковой. Оба раза число сочинили правдоподобным на
    # вид, и оба раза его не поймал ни один барьер: brand-guardian сверяет
    # утверждение, red-team — убедительность, сторож парности сравнивает
    # оформление побайтно и прозу не читает вовсе.
    #
    # Поэтому проверка механическая и узкая: у двух величин, у которых
    # формула задаёт физические границы, число сверяется с границами.
    # `metrics/efficiency.py` продукта: бег — `GAP × 60 / средний пульс`,
    # GAP в м/с (числитель не бывает выше ~300 м/мин, знаменатель ниже
    # ~120 уд/мин на ровной аэробной работе, где величина только и
    # печатается); вело — `нормализованная мощность / средний пульс`.
    # Границы взяты шире реального разброса: ловим порядок, а не вкус.
    DEMO_RANGES = (
        (r"([0-9]+[.,][0-9]+)\s*(?:m/min per heartbeat|м/мин на удар)", 0.8, 2.5,
         "экономичность бега в метрах в минуту на удар"),
        (r"([0-9]+[.,][0-9]+)\s*(?:W per beat|Вт на удар)", 0.5, 4.0,
         "экономичность на велосипеде в ваттах на удар"),
    )
    for path in sorted(sum((list(ROOT.glob(g)) for g in PAGE_GLOBS), [])):
        rel = str(path.relative_to(ROOT))
        text = path.read_text(encoding="utf-8")
        for pattern, low, high, name in DEMO_RANGES:
            for raw in re.findall(pattern, text):
                value = float(raw.replace(",", "."))
                if not low <= value <= high:
                    problems.append(
                        f"{rel}: {name} — {raw}. Формула продукта даёт "
                        f"{low}–{high}; показанное число вне порядка, "
                        "посчитай его той же формулой, что и продукт"
                    )

    if problems:
        print("\nРАСХОЖДЕНИЯ:\n")
        for p in problems:
            print(f"  • {p}")
        print(f"\nвсего: {len(problems)}")
        return 1

    print(
        f"Разметка сходится: FAQ на {len(FAQ_PAGES)} страницах совпадает с текстом, "
        f"цены на {len(PRICE_PAGES)} — названы на самих страницах, "
        f"{len(listed)} адресов карты сайта отвечают сами за себя."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
