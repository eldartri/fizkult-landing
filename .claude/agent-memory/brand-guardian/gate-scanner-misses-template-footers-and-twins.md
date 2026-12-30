---
name: gate-scanner-misses-template-footers-and-twins
description: Счёт «обещаний без ворот» сверять поиском по шаблонным хвостам страниц («разбирает их словами», «обычную норму по этому виду») и по EN-близнецу каждой правленой
metadata:
  type: feedback
---

30.12.2026, класс «обещание без ворот», второй круг: заявлено «109 с обещанием, 9 настоящих без оговорки». Мимо прошли `garmin/{sleep-coach,pacepro,running-tolerance,cycling-ability}`, `apple-watch-dlya-bega`, `aerobnaya-baza` (ни одного слова о тарифе на странице) и `en/garmin/lactate-threshold` при заявлении «у восьми из девяти EN нет». Отдельно полтора десятка `garmin/*` с хвостом «разбирает тренировки в Telegram» без тарифа.

**Why:** сканер по «норма/метка/кнопка» не знает формулировок «твоя обычная норма по этому виду», «сравнение с твоей нормой», а наличие EN проверялось на глаз.

**How to apply:** грепать `разбирает (их|тренировки)|обычную норму по этому виду|с твоей нормой|твою личную норму` и вычитать список файлов с `Basic|Light|пробн`; для каждой правленой страницы делать Glob `en/**/<имя>.html`. В дописанной оговорке проверять все ворота абзаца (слово уровня, «ИИ-разбор», «говорит словами»), а не только норму и метку. Третий круг того же дня: заявлено «96/95/0, EN все оговорены» — без оговорки 19 страниц: 11 `en/garmin/*` (хвост «reviews your training» не поправлен, поправлен только «talks them through»), `en/garmin/{training-load,training-readiness,race-predictor,training-effect}`, `calc/pace`, `en/calc/{pace,predict}`, `garmin/pulse-ox`. Проверка счёта: files_with_matches по `Light[ ,;.]|Basic|пробн|trial week` и вычесть из списка обещаний; `Pro\b` в шаблон не брать (ловит модели приборов).

Связано: [[gate-added-to-one-paragraph-only]], [[gate-sentence-covers-only-the-button]].
