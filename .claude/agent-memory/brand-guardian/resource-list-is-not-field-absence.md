---
name: resource-list-is-not-field-absence
description: «Прибор X не отдаёт пульс покоя/HRV» выведено из supported_resources Junction — это перечень потоков, не полей сводки сна и суток; отрицание о чужом приборе
metadata:
  type: feedback
---

30.12.2026, страница для тренера чуть не вышла со строкой «WHOOP отдаёт сон, но ни пульса покоя, ни вариабельности» — ложь в минус о чужом приборе.

**Why:** у `whoop_v2` в Junction три ресурса (activity, sleep, workouts) и нет ресурсов `hrv`/`heartrate`. Но это временные ряды. Код пишет HRV и пульс покоя из полей сводки (`ingest/writers.py` — `average_hrv`, `hr_resting` сессии сна; `ingest/normalize.py` — `heart_rate.resting_bpm` суток), а `tests/test_night_gate_knows_whose_sleep_4929.py` записывает живой случай: сон WHOOP заполнил и `sleep`, и `hrv`.

**How to apply:** всякое «прибор не отдаёт величину» проверять по пути записи величины (writers/normalize) и по живым замерам/тестам, а не по списку ресурсов. Нет замера по полю — писать «не проверяли», а не «не отдаёт».
