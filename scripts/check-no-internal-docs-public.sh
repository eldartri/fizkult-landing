#!/usr/bin/env bash
# Сторож: внутренние документы репозитория не отдаются живым сайтом.
#
# Почему он вообще нужен. Cloudflare Pages собирает этот сайт без build-команды,
# output — корень репозитория. Значит по умолчанию публичен КАЖДЫЙ файл, который
# сюда положили: не только страницы, но и тексты контура, чек-листы, спецы и
# исходники. 23.10.2026 так были публичны восемь .md (включая цену
# неанонсированного тарифа), два .jsx и каталог scripts/.
#
# Закрыто правилами в `_redirects`. Сторож проверяет, что правило живое.
#
# 🔴 Смотреть на КОД ОТВЕТА здесь нельзя, и это не придирка: Pages отдаёт 200 с
# главной страницей на любой несуществующий адрес, поэтому «200» одинаково
# значит и «файл публичен», и «файла нет вовсе». Признак — `content-type`:
# документ выдаёт себя своим типом (text/markdown, text/x-python, text/jsx), а
# закрытый адрес отвечает редиректом или отдаёт text/html.
#
# Запускать РУКАМИ после пуша (Actions в аккаунте не стартует с 20.09.2026) —
# деплой Pages идёт около минуты, раньше смысла нет.
#
# Новый внутренний файл в корне — строка в `_redirects` и строка здесь.
#
# 🔴 30.12.2026: список ВЕДЁТСЯ РУКАМИ, и ровно поэтому он пропустил целый
# каталог. `.claude/agent-memory/` отдавался живым сайтом с кодом 200 —
# 7815 байт внутренних разборов барьеров, с номерами задач и путями в
# коде. Контрольный выстрел той же формы (`MEMORY-zzz.md`) дал 404, то
# есть отдавалось по-настоящему. Правило в `_redirects` теперь на каталог
# (`/.claude/*`), а не на файл: список файлов внутри него вести нельзя,
# барьеры заводят новые сами.
#
#   ./scripts/check-no-internal-docs-public.sh [база]
#   база по умолчанию https://fizkult.ai

set -u

BASE="${1:-https://fizkult.ai}"

PATHS=(
  COPY.md
  SPEC.md
  CHECKLIST.md
  DEPLOY.md
  DEEPLINKS.md
  INTERACTIONS.md
  EN.md
  README.md
  constructivist-landing.jsx
  landing-inside.jsx
  scripts/check-locale-parity.py
  scripts/check-no-internal-docs-public.sh
  source/constructivist-landing.jsx
  source/landing-inside.jsx
  .claude/agent-memory/red-team/MEMORY.md
  .claude/agent-memory/brand-guardian/MEMORY.md
  .claude/settings.json
  .gitignore
)

# Отдельный список для внутренних страниц (`.html`), и это не прихоть: признак
# `content-type` их не ловит — черновик страницы отдаётся тем же text/html, что
# и сайт, то есть пропал бы в проверке выше как «отдана страница сайта».
# Здесь закрытым считается ТОЛЬКО редирект.
PATHS_HTML=(
  drafts/oferta-next.html
)

# Зеркало: страницы, которые обязаны остаться публичными. Без него сторож
# зеленел бы и на правиле `/* / 302`, то есть на сломанном сайте. Адреса
# БЕЗ `.html`: Pages уводит `/tarify.html` на `/tarify` постоянным редиректом,
# и проверять надо тот адрес, который открывает человек.
PUBLIC=(
  ""
  tarify
  oferta
  privacy
  whitepaper
  en/
  en/pricing
  en/privacy
  en/terms
)

# Публичное, что обязано отдаваться: разборы серии «Метрики Garmin» и
# служебные файлы. Формат строки: `адрес ожидаемый-тип [маркер в теле]`.
#
# Почему мало кода ответа. До 29.10.2026 Pages отвечал 200 с текстом ГЛАВНОЙ
# на любой несуществующий адрес, то есть «200» одинаково значило «лежит» и
# «нет». Заведён `404.html` — теперь отсутствующее отдаётся как 404 (это и
# проверяется ниже отдельным блоком). Но у страницы того же типа, что
# главная, совпадения типа всё равно мало: маркер в теле — третье поле —
# отличает нашу страницу от любой другой, отданной вместо неё.
PUBLIC_FILES=(
  "garmin/ text/html https://fizkult.ai/garmin/"
  "garmin/training-effect.pdf application/pdf"
  "garmin/training-effect text/html https://fizkult.ai/garmin/training-effect"
  "garmin/sleep-score.pdf application/pdf"
  "garmin/sleep-score text/html https://fizkult.ai/garmin/sleep-score"
  "garmin/vo2max.pdf application/pdf"
  "garmin/vo2max text/html https://fizkult.ai/garmin/vo2max"
  "garmin/training-status.pdf application/pdf"
  "garmin/training-status text/html https://fizkult.ai/garmin/training-status"
  "garmin/body-battery.pdf application/pdf"
  "garmin/body-battery text/html https://fizkult.ai/garmin/body-battery"
  "garmin/stress.pdf application/pdf"
  "garmin/stress text/html https://fizkult.ai/garmin/stress"
  "garmin/training-readiness.pdf application/pdf"
  "garmin/training-readiness text/html https://fizkult.ai/garmin/training-readiness"
  "garmin/recovery-time.pdf application/pdf"
  "garmin/recovery-time text/html https://fizkult.ai/garmin/recovery-time"
  "garmin/hrv-status.pdf application/pdf"
  "garmin/hrv-status text/html https://fizkult.ai/garmin/hrv-status"
  # Нагрузка (23.11) в список не попала в день выпуска — дописана вместе
  # с прогнозом в ту же ночь. Выпустил разбор — допиши обе строки сразу:
  # сторож проверяет ровно то, что в нём перечислено, и молчит про остальное.
  "garmin/training-load.pdf application/pdf"
  "garmin/training-load text/html https://fizkult.ai/garmin/training-load"
  "garmin/race-predictor.pdf application/pdf"
  "garmin/race-predictor text/html https://fizkult.ai/garmin/race-predictor"
  "garmin/lactate-threshold.pdf application/pdf"
  "garmin/lactate-threshold text/html https://fizkult.ai/garmin/lactate-threshold"
  "garmin/fitness-age text/html https://fizkult.ai/garmin/fitness-age"
  "garmin/fitness-age.pdf application/pdf"
  "garmin/pulse-ox text/html https://fizkult.ai/garmin/pulse-ox"
  "garmin/pulse-ox.pdf application/pdf"
  "garmin/track-run text/html https://fizkult.ai/garmin/track-run"
  "garmin/track-run.pdf application/pdf"
  "garmin/satiq-gps text/html https://fizkult.ai/garmin/satiq-gps"
  "garmin/satiq-gps.pdf application/pdf"
  "garmin/workout-execution-score text/html https://fizkult.ai/garmin/workout-execution-score"
  "garmin/workout-execution-score.pdf application/pdf"
  "garmin/heat-altitude-acclimation text/html https://fizkult.ai/garmin/heat-altitude-acclimation"
  "garmin/heat-altitude-acclimation.pdf application/pdf"
  "garmin/power-curve text/html https://fizkult.ai/garmin/power-curve"
  "garmin/power-curve.pdf application/pdf"
  "garmin/morning-evening-report text/html https://fizkult.ai/garmin/morning-evening-report"
  "garmin/morning-evening-report.pdf application/pdf"
  "garmin/recovery-heart-rate text/html https://fizkult.ai/garmin/recovery-heart-rate"
  "garmin/recovery-heart-rate.pdf application/pdf"
  "garmin/swolf text/html https://fizkult.ai/garmin/swolf"
  "garmin/swolf.pdf application/pdf"
  "garmin/intensity-minutes text/html https://fizkult.ai/garmin/intensity-minutes"
  "garmin/intensity-minutes.pdf application/pdf"
  "garmin/daily-suggested-workouts text/html https://fizkult.ai/garmin/daily-suggested-workouts"
  "garmin/daily-suggested-workouts.pdf application/pdf"
  "garmin/pacepro text/html https://fizkult.ai/garmin/pacepro"
  "garmin/pacepro.pdf application/pdf"
  "garmin/critical-swim-speed text/html https://fizkult.ai/garmin/critical-swim-speed"
  "garmin/critical-swim-speed.pdf application/pdf"
  "garmin/cycling-ability text/html https://fizkult.ai/garmin/cycling-ability"
  "garmin/cycling-ability.pdf application/pdf"
  "garmin/running-economy text/html https://fizkult.ai/garmin/running-economy"
  "garmin/running-economy.pdf application/pdf"
  "garmin/sleep-coach text/html https://fizkult.ai/garmin/sleep-coach"
  "garmin/sleep-coach.pdf application/pdf"
  "garmin/stamina text/html https://fizkult.ai/garmin/stamina"
  "garmin/stamina.pdf application/pdf"
  "garmin/power-guide text/html https://fizkult.ai/garmin/power-guide"
  "garmin/power-guide.pdf application/pdf"
  "garmin/running-tolerance text/html https://fizkult.ai/garmin/running-tolerance"
  "garmin/running-tolerance.pdf application/pdf"
  "garmin/ftp text/html https://fizkult.ai/garmin/ftp"
  "garmin/ftp.pdf application/pdf"
  "garmin/performance-condition text/html https://fizkult.ai/garmin/performance-condition"
  "garmin/performance-condition.pdf application/pdf"
  "garmin/why-metric-missing text/html https://fizkult.ai/garmin/why-metric-missing"
  "garmin/why-metric-missing.pdf application/pdf"
  "garmin/running-dynamics text/html https://fizkult.ai/garmin/running-dynamics"
  "garmin/running-dynamics.pdf application/pdf"
  "garmin/running-power text/html https://fizkult.ai/garmin/running-power"
  "garmin/running-power.pdf application/pdf"
  "garmin/endurance-hill-score text/html https://fizkult.ai/garmin/endurance-hill-score"
  "garmin/endurance-hill-score.pdf application/pdf"
  "garmin/climbpro text/html https://fizkult.ai/garmin/climbpro"
  "garmin/climbpro.pdf application/pdf"
  "garmin/cycling-dynamics text/html https://fizkult.ai/garmin/cycling-dynamics"
  "garmin/cycling-dynamics.pdf application/pdf"
  "garmin/chest-strap text/html https://fizkult.ai/garmin/chest-strap"
  "garmin/chest-strap.pdf application/pdf"
  "garmin/index-sleep-monitor-and-scales text/html https://fizkult.ai/garmin/index-sleep-monitor-and-scales"
  "garmin/index-sleep-monitor-and-scales.pdf application/pdf"
  # Гайд «Сон и тренировки» (24.12) — не разбор серии, а отдельное издание,
  # но пара та же: страница и файл с тем же текстом.
  "son-i-trenirovki text/html https://fizkult.ai/son-i-trenirovki"
  "son-i-trenirovki.pdf application/pdf"
  # Английская половина серии. Догоняет русскую (заказ владельца 21.11.2026
  # — обе половины за две недели) — выпустил близнец, допиши сюда обе строки,
  # страницу и PDF. Английские PDF появились 22.11.2026: пак собирается прямо
  # со страницы (`marketing-office/scripts/pdf-pack/from_page.py`), поэтому
  # отдельного английского текста заводить не пришлось.
  "en/garmin/ text/html https://fizkult.ai/en/garmin/"
  "en/garmin/body-battery text/html https://fizkult.ai/en/garmin/body-battery"
  "en/garmin/body-battery.pdf application/pdf"
  "en/garmin/stress text/html https://fizkult.ai/en/garmin/stress"
  "en/garmin/stress.pdf application/pdf"
  "en/garmin/training-readiness text/html https://fizkult.ai/en/garmin/training-readiness"
  "en/garmin/training-readiness.pdf application/pdf"
  "en/garmin/vo2max text/html https://fizkult.ai/en/garmin/vo2max"
  "en/garmin/vo2max.pdf application/pdf"
  "en/garmin/sleep-score text/html https://fizkult.ai/en/garmin/sleep-score"
  "en/garmin/sleep-score.pdf application/pdf"
  "en/garmin/training-effect text/html https://fizkult.ai/en/garmin/training-effect"
  "en/garmin/training-effect.pdf application/pdf"
  "en/garmin/training-status text/html https://fizkult.ai/en/garmin/training-status"
  "en/garmin/training-status.pdf application/pdf"
  "en/garmin/recovery-time text/html https://fizkult.ai/en/garmin/recovery-time"
  "en/garmin/recovery-time.pdf application/pdf"
  "en/garmin/hrv-status text/html https://fizkult.ai/en/garmin/hrv-status"
  "en/garmin/hrv-status.pdf application/pdf"
  "en/garmin/training-load text/html https://fizkult.ai/en/garmin/training-load"
  "en/garmin/training-load.pdf application/pdf"
  "en/garmin/race-predictor text/html https://fizkult.ai/en/garmin/race-predictor"
  "en/garmin/race-predictor.pdf application/pdf"
  "en/garmin/lactate-threshold text/html https://fizkult.ai/en/garmin/lactate-threshold"
  "en/garmin/lactate-threshold.pdf application/pdf"
  "en/garmin/fitness-age text/html https://fizkult.ai/en/garmin/fitness-age"
  "en/garmin/fitness-age.pdf application/pdf"
  "en/garmin/pulse-ox text/html https://fizkult.ai/en/garmin/pulse-ox"
  "en/garmin/pulse-ox.pdf application/pdf"
  "en/garmin/track-run text/html https://fizkult.ai/en/garmin/track-run"
  "en/garmin/track-run.pdf application/pdf"
  "en/garmin/satiq-gps text/html https://fizkult.ai/en/garmin/satiq-gps"
  "en/garmin/satiq-gps.pdf application/pdf"
  "en/garmin/workout-execution-score text/html https://fizkult.ai/en/garmin/workout-execution-score"
  "en/garmin/workout-execution-score.pdf application/pdf"
  "en/garmin/heat-altitude-acclimation text/html https://fizkult.ai/en/garmin/heat-altitude-acclimation"
  "en/garmin/heat-altitude-acclimation.pdf application/pdf"
  "en/garmin/power-curve text/html https://fizkult.ai/en/garmin/power-curve"
  "en/garmin/power-curve.pdf application/pdf"
  "en/garmin/morning-evening-report text/html https://fizkult.ai/en/garmin/morning-evening-report"
  "en/garmin/morning-evening-report.pdf application/pdf"
  "en/garmin/recovery-heart-rate text/html https://fizkult.ai/en/garmin/recovery-heart-rate"
  "en/garmin/recovery-heart-rate.pdf application/pdf"
  "en/garmin/swolf text/html https://fizkult.ai/en/garmin/swolf"
  "en/garmin/swolf.pdf application/pdf"
  "en/garmin/intensity-minutes text/html https://fizkult.ai/en/garmin/intensity-minutes"
  "en/garmin/intensity-minutes.pdf application/pdf"
  "en/garmin/daily-suggested-workouts text/html https://fizkult.ai/en/garmin/daily-suggested-workouts"
  "en/garmin/daily-suggested-workouts.pdf application/pdf"
  "en/garmin/pacepro text/html https://fizkult.ai/en/garmin/pacepro"
  "en/garmin/pacepro.pdf application/pdf"
  "en/garmin/critical-swim-speed text/html https://fizkult.ai/en/garmin/critical-swim-speed"
  "en/garmin/critical-swim-speed.pdf application/pdf"
  "en/garmin/cycling-ability text/html https://fizkult.ai/en/garmin/cycling-ability"
  "en/garmin/cycling-ability.pdf application/pdf"
  "en/garmin/running-economy text/html https://fizkult.ai/en/garmin/running-economy"
  "en/garmin/running-economy.pdf application/pdf"
  "en/garmin/sleep-coach text/html https://fizkult.ai/en/garmin/sleep-coach"
  "en/garmin/sleep-coach.pdf application/pdf"
  "en/garmin/stamina text/html https://fizkult.ai/en/garmin/stamina"
  "en/garmin/stamina.pdf application/pdf"
  "en/garmin/power-guide text/html https://fizkult.ai/en/garmin/power-guide"
  "en/garmin/power-guide.pdf application/pdf"
  "en/garmin/running-tolerance text/html https://fizkult.ai/en/garmin/running-tolerance"
  "en/garmin/running-tolerance.pdf application/pdf"
  "en/garmin/ftp text/html https://fizkult.ai/en/garmin/ftp"
  "en/garmin/ftp.pdf application/pdf"
  "en/garmin/performance-condition text/html https://fizkult.ai/en/garmin/performance-condition"
  "en/garmin/performance-condition.pdf application/pdf"
  "en/garmin/why-metric-missing text/html https://fizkult.ai/en/garmin/why-metric-missing"
  "en/garmin/why-metric-missing.pdf application/pdf"
  "en/garmin/running-dynamics text/html https://fizkult.ai/en/garmin/running-dynamics"
  "en/garmin/running-dynamics.pdf application/pdf"
  "en/garmin/running-power text/html https://fizkult.ai/en/garmin/running-power"
  "en/garmin/running-power.pdf application/pdf"
  "en/garmin/endurance-hill-score text/html https://fizkult.ai/en/garmin/endurance-hill-score"
  "en/garmin/endurance-hill-score.pdf application/pdf"
  "en/garmin/climbpro text/html https://fizkult.ai/en/garmin/climbpro"
  "en/garmin/climbpro.pdf application/pdf"
  "en/garmin/cycling-dynamics text/html https://fizkult.ai/en/garmin/cycling-dynamics"
  "en/garmin/cycling-dynamics.pdf application/pdf"
  "en/garmin/chest-strap text/html https://fizkult.ai/en/garmin/chest-strap"
  "en/garmin/chest-strap.pdf application/pdf"
  "en/garmin/index-sleep-monitor-and-scales text/html https://fizkult.ai/en/garmin/index-sleep-monitor-and-scales"
  "en/garmin/index-sleep-monitor-and-scales.pdf application/pdf"
  # Калькуляторы. Считают в браузере, поэтому открытость адреса — это и есть
  # вся их доставка: страница не отвечает — сервиса нет. Выпустил новый
  # калькулятор, допиши сюда обе строки, русскую и английскую.
  "calc/pace text/html https://fizkult.ai/calc/pace"
  "en/calc/pace text/html https://fizkult.ai/en/calc/pace"
  "calc/predict text/html https://fizkult.ai/calc/predict"
  "en/calc/predict text/html https://fizkult.ai/en/calc/predict"
  "calc/hr-zones text/html https://fizkult.ai/calc/hr-zones"
  "en/calc/hr-zones text/html https://fizkult.ai/en/calc/hr-zones"
  "calc/ text/html https://fizkult.ai/calc/"
  "en/calc/ text/html https://fizkult.ai/en/calc/"
  "calc/bmi text/html https://fizkult.ai/calc/bmi"
  "en/calc/bmi text/html https://fizkult.ai/en/calc/bmi"
  "robots.txt text/plain"
  "sitemap.xml application/xml"
  "llms.txt text/plain"
)

# Несуществующие адреса: обязаны отвечать 404, а не 200 с главной. Второй —
# внутри каталога разборов: там ошибка в адресе вероятнее всего.
MISSING_PATHS=(
  "zzz-such-page-never-existed"
  "garmin/zzz-such-page-never-existed"
)

# Потолок на запрос. Повод (22.11.2026): прогон завис на восемнадцать минут —
# у curl не было ни --max-time, ни --connect-timeout, и одно подвисшее
# соединение остановило весь сторож молча. Сторож, который может не
# вернуться, не проверяется никем.
TIMEOUTS="--connect-timeout 10 --max-time 25"

# Опрос одного адреса. Три попытки, пока ответа нет вовсе.
#
# Повод (22.11.2026, вечер): прогон объявил СЛОМАН на несуществующем адресе —
# «отвечает 000 вместо 404». Руками тот же адрес трижды ответил 404. У curl
# 000 означает, что ответа не было (обрыв, таймаут, срез под частыми
# запросами), а не что сервер так ответил. Разница важна в обе стороны:
# на этой проверке 000 даёт ложную тревогу, а в двух верхних циклах тот же
# 000 уходил в ветку «закрыт» — то есть открытый внутренний файл выглядел
# бы закрытым. Три попытки были заведены в тот же день, но только у одного
# цикла из четырёх; здесь они становятся общими.
#
# Печатает: "<код> <content-type>".
probe() {
  local url="$1" code ctype
  for attempt in 1 2 3; do
    read -r code ctype <<<"$(curl -s $TIMEOUTS -o /dev/null -w "%{http_code} %{content_type}" "$url")"
    [ "$code" != "000" ] && break
    [ "$attempt" != "3" ] && sleep 2
  done
  echo "$code $ctype"
}

fail=0

for p in "${PATHS[@]}"; do
  read -r code ctype <<<"$(probe "$BASE/$p")"
  case "$code" in
    000)
      echo "СЛОМАН:  $BASE/$p не ответил за три попытки — закрыт он или открыт, неизвестно"
      fail=1
      ;;
    30*)
      echo "закрыт:  $p (редирект $code)"
      ;;
    200)
      case "$ctype" in
        text/html*)
          echo "закрыт:  $p (200, но отдана страница сайта, не файл)"
          ;;
        *)
          echo "ОТКРЫТ:  $BASE/$p — отдан сам файл ($ctype)"
          fail=1
          ;;
      esac
      ;;
    *)
      echo "закрыт:  $p ($code)"
      ;;
  esac
done

for p in "${PATHS_HTML[@]}"; do
  read -r code _ <<<"$(probe "$BASE/$p")"
  case "$code" in
    000)
      echo "СЛОМАН:  $BASE/$p не ответил за три попытки — закрыт он или открыт, неизвестно"
      fail=1
      ;;
    30*)
      echo "закрыт:  $p (редирект $code)"
      ;;
    200)
      echo "ОТКРЫТ:  $BASE/$p — внутренняя страница открывается"
      fail=1
      ;;
    *)
      echo "закрыт:  $p ($code)"
      ;;
  esac
done

for p in "${PUBLIC[@]}"; do
  read -r code _ <<<"$(probe "$BASE/$p")"
  if [ "$code" = "000" ]; then
    echo "СЛОМАН:  $BASE/$p не ответил за три попытки"
    fail=1
  elif [ "$code" != "200" ]; then
    echo "СЛОМАН:  $BASE/$p отвечает $code — публичная страница перестала открываться"
    fail=1
  else
    echo "открыт:  /${p} (200)"
  fi
done

# Три попытки на адрес. Повод (22.11.2026): три прогона подряд дали три
# разных одиночных отказа — 000, обрезанное тело, снова полный ответ, —
# и каждый раз curl вручную показывал страницу целиком. Это не находка,
# а срез под частыми последовательными запросами; сторож, который врёт
# раз в прогон, перестаёт читаться как сторож.
for row in "${PUBLIC_FILES[@]}"; do
  read -r p want marker <<<"$row"
  typeok=0; markerok=0; code=000
  for attempt in 1 2 3; do
    read -r code ctype <<<"$(curl -s $TIMEOUTS --retry 2 --retry-all-errors -o /dev/null -w "%{http_code} %{content_type}" "$BASE/$p")"
    case "$ctype" in
      "$want"*) typeok=1 ;;
      *)        typeok=0 ;;
    esac
    markerok=1
    if [ -n "$marker" ] && ! curl -s $TIMEOUTS --retry 2 --retry-all-errors "$BASE/$p" | grep -qF "$marker"; then
      markerok=0
    fi
    [ "$code" = "200" ] && [ "$typeok" = "1" ] && [ "$markerok" = "1" ] && break
    [ "$attempt" != "3" ] && sleep 2
  done
  if [ "$code" != "200" ]; then
    echo "СЛОМАН:  $BASE/$p отвечает $code — публичный файл не отдаётся"
    fail=1
  elif [ "$typeok" = "0" ]; then
    echo "СЛОМАН:  $BASE/$p отдаёт '$ctype' вместо $want — публичный файл не отдаётся"
    fail=1
  elif [ "$markerok" = "0" ]; then
    echo "СЛОМАН:  $BASE/$p отдан, но без '$marker' — по адресу лежит не та страница"
    fail=1
  else
    echo "открыт:  /$p ($ctype)"
  fi
done

for p in "${MISSING_PATHS[@]}"; do
  read -r code _ <<<"$(probe "$BASE/$p")"
  if [ "$code" = "404" ]; then
    echo "404:     /$p (как и должно)"
  elif [ "$code" = "000" ]; then
    echo "СЛОМАН:  $BASE/$p не ответил за три попытки — 404 это или нет, неизвестно"
    fail=1
  else
    echo "СЛОМАН:  $BASE/$p отвечает $code вместо 404 — несуществующий адрес выдаёт"
    echo "         страницу, и поисковик складывает такие адреса как дубли. Проверь,"
    echo "         что 404.html лежит в корне репозитория и доехал в сеть."
    fail=1
  fi
done

if [ "$fail" = "1" ]; then
  echo
  echo "Сторож красный. Правила — в ./_redirects."
  exit 1
fi

echo
echo "Сторож зелёный: внутреннее закрыто, публичное открыто."
