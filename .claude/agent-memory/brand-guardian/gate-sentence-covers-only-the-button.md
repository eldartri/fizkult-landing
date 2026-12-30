---
name: gate-sentence-covers-only-the-button
description: Оговорка о тарифе стоит только у кнопки «ИИ-разбор», а вывод и норма в соседней фразе обещаны всем; EN-близнецы остаются непоправленными
metadata:
  type: feedback
---

Ворота `judgements` проверять у КАЖДОГО из трёх обещаний абзаца отдельно: норма, короткий вывод с «что делать сегодня», кнопка. Оговорка после кнопки первые два не покрывает.

**Why:** 30.12.2026, правка класса «устройство утреннего письма»: вывод вернули в текст, а «в пробную неделю, на Basic и на Pro» оставили только при разборе (`garmin/hrv-status`, `garmin/daily-suggested-workouts`, `beg-5-km`, `rost-nedelnogo-obema`, `son-i-trenirovki`). Проход по своим русским образцам пропустил `en/*` («a read-out arrives in words») и главную («по кнопке — шаг на сегодня»).

**How to apply:** после правки грепать `en/` словами `in words|in plain words|today's step|on a tap what to do`, а корень — `index.html` и `llms.txt`. См. [[light-tier-absolute-denials]].
