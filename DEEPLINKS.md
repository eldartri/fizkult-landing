# DEEPLINKS.md — ссылки со страницы в бота

**Сверено с кодом продукта: 2026-12-16** (`fizkult-v2@origin/main`, сверялось по `git show origin/main:<путь>`, не по рабочей копии).
**Сверено с собственными страницами: 2026-12-16** (`fizkult-landing@origin/main` `75ae361` + правка этого же дня).

## Что здесь правда сегодня

Каждая ссылка в бота несёт `?start=site_<язык>_<место>`. Продукт записывает это значение, читает его одно место, и поэтому метка — единственный способ узнать, какая дверь сайта привела человека.

**Где оно живёт в продукте.** `webhook_bot.py::_process_start` берёт сырой хвост `/start` и отдаёт его в `onboarding/acquisition.py::normalize_payload` → колонка `users.acquisition_source` (миграция 0103, issue #4327). Белого списка значений нет: валидируется только формат, `^[A-Za-z0-9_-]{1,64}$`, а всё, что его не прошло, молча становится `organic`. Значит придумать новую метку можно без правки кода — но опечатка не падает с ошибкой, она тихо исчезает в `organic`.

**Чужих пространств имён мы не задеваем.** Разборщики payload ловят свои префиксы: `league_inv_`, `league_join_`, `league_story_`, литерал `league_stories` (`community/league_bot.py:24-27`), `athcard_` (`sharecard/web.py:31`), плюс промокоды и приглашения тренера. Ни один не начинается на `site_`.

## Правило именования

```
site_<раздел>[_<место>]        — русская страница
site_en_<раздел>[_<место>]     — её английский двойник
```

Русская форма — базовая, английская получает `_en_` сразу после `site`. Это не вкус, а условие сверки: `scripts/check-locale-parity.py::_norm_start` сводит английскую метку к русской и падает, если после этого пара не сошлась. Схему с `site_ru_…` на обеих сторонах сторож считает расхождением — и правильно делает: она обнулила бы накопленный счёт пятидесяти русских страниц Garmin ради симметрии, которую никто не читает.

Отдельный случай — **страница, у которой русский и английский адрес разные по делу**: `tarify.html` ↔ `en/pricing.html`. Там метка повторяет адрес своей стороны (`site_tarify_pro` ↔ `site_en_pricing_pro`), а сторож сводит имя страницы к русскому.

- **раздел** — откуда ссылка: `garmin_vo2max`, `calc_pace`, `tarify`, `plans`, `gh_device`.
- **место** — какая именно кнопка, если на странице их больше одной: `nav`, `hero`, `doors`, `tiers`, `final`, `sticky`, `footer`, `back`, `trial`, `light`, `basic`, `pro`, `out` (кнопка под результатом калькулятора), `top`, `end`, `step`.

Новая кнопка на странице → новая метка, а не чужая. **Две кнопки с одной меткой — это не экономия, а потеря:** они сливаются в один счёт, и какая из них работает, узнать потом нельзя ничем.

## Что было до 16.12.2026 и почему исправлено

Файл утверждал, что ссылки голые и payload нигде не записывается. Это перестало быть правдой с миграции 0103, а документ простоял со старой датой сверки — ровно тот класс, против которого в доме маркетинга заведена колонка «сверено с кодом».

Сами метки к 16.12 разъехались на три схемы и несли два настоящих дефекта:

1. **Семь разных кнопок главной несли одну метку `site_ru`**, и столько же на английской — `site_en`: меню, первый экран, конец сценариев, тарифы, FAQ «я тренер», финальный блок, липкая панель. Восемь мест страницы тарифов — одну `site_tarify`, и столько же на `en/pricing.html`. Эти страницы были неизмеримы по построению.
2. **Двенадцать английских страниц Garmin несли метку своего русского двойника** (`site_garmin_pacepro`, `…_sleep_coach`, `…_running_economy` и ещё девять). Английский приход по этим темам считался русским — то есть хуже, чем не считался: он врал в чужой счёт.

Плюс разнобой: у части английских страниц язык стоял префиксом (`site_en_garmin_ftp`), у части суффиксом (`site_garmin_hrv_en`), у двенадцати — никак.

**Что при этом тронуто, а что нет.** Переименована только английская сторона и те русские кнопки, у которых метки толком не было (`site_ru` → `site_nav`, `site_hero`, …; `site_tarify` → `site_tarify_nav`, `…_pro`, …). Русские имена, которые уже что-то значили — все пятьдесят `site_garmin_*`, все `site_calc_*`, `site_coach`, `site_club_solo` — оставлены как есть: переименовать их значило бы разорвать ряд ради симметрии. У бывших общих двенадцати ряд всё равно разорван, но там это и есть починка — английский приход перестаёт течь в русский счёт.

**Сторож по дороге подрос.** `_norm_start` сводил имя страницы к русскому по `\b`, а в `site_pricing_back` после имени идёт `_` — границы слова там нет, и составная метка проходила мимо замены. Заменено на `(?![A-Za-z0-9])`: то же правило, теперь и для «имя страницы + место кнопки».

## Карта живых меток

| Страница | Метки |
|---|---|
| `index.html` | `site_nav` · `site_hero` · `site_athlete` · `site_coach` · `site_coach_faq` · `site_device` · `site_band` · `site_final` · `site_club_solo` |
| `en/index.html` | те же места с `site_en_…` |
| `how/index.html` | `site_how` (первый экран) · `site_how_nav` · `site_how_doors` · `site_how_tiers` · `site_how_coach` · `site_how_club_solo` · `site_how_final` |
| `en/how/index.html` | те же места с `site_en_how_…` |
| `tarify.html` | `site_tarify_nav` · `…_trial` · `…_light` · `…_basic` · `…_pro` · `…_final` · `…_back` · `…_footer` |
| `en/pricing.html` | те же места с `site_en_pricing_…` |
| `plans.html` | `site_plans_top` · `site_plans_limits` · `site_plans_end` |
| `calc/*` | `site_calc_<калькулятор>` (кнопка на странице) и `…_out` (кнопка под результатом); английские — `site_en_calc_…` |
| `garmin/*` (50 страниц) | `site_garmin_<метрика>`; английские — `site_en_garmin_<метрика>` |
| `how/google-health.html` | `site_gh_device_step` · `site_gh_device_end` |
| `how/garmin-workouts.html` | `site_how_garmin_workouts` |
| `how/start.html` | `site_how_start` |
| `how/club.html` | метки нет: кнопки ведут в клубного бота `@fizkultai_club`, а он `/start` с хвостом в `acquisition_source` не пишет (сверено 30.12.2026 с `fizkult-v2@origin/main` `d86a13a9c`, `community/webhook.py`) |
| `clubs/`, `en/clubs/` | ссылки строит `assets/league/render.mjs`, не HTML: `league_create_utm_site-clubs` (`…-en`) · `league_join_<клуб>` · `league_story_<клуб>` — пространство имён лиги, на `site_` не переименовывать |
| `how/trener.html` | `site_how_trener` |
| `ai-trener-po-begu.html` | `site_ai_coach_mid` (середина) · `site_ai_coach` (конец) |
| `onlajn-trener.html` | `site_online_coach` |
| `velotrenirovki.html` | `site_bike` |
| `analiz-trenirovki.html` | `site_analysis` |
| `beg-s-nulya.html` | `site_beg_start` |
| `podgotovka-k-polumarafonu.html` | `site_half` |
| `sportivnye-chasy.html` | `site_watches` |
| `chasy-kakie-dannye-otdayut.html` | `site_chasy_dannye` |
| `chto-chasy-znayut-o-sne.html` | `site_chto_chasy_son` |
| `tochnost-gps-v-chasah.html` | `site_gps_tochnost` |
| `odna-probezhka-raznye-chisla.html` | `site_odna_probezhka` |
| `variabelnost-pulsa.html` | `site_hrv` |
| `chasy-stress.html` | `site_chasy_stress` |
| `puls-pokoya.html` | `site_puls_pokoya` |
| `gotovnost-k-trenirovke.html` | `site_gotovnost` |
| `dreif-pulsa.html` | `site_dreif` |
| `maksimalnyj-puls.html` | `site_hrmax` |
| `kalorii-na-trenirovke.html` | `site_kalorii` |
| `porog-laktata.html` | `site_porog_laktata` |
| `polya-trenirovki-v-chasah.html` | `site_polya_trenirovki` |
| `apple-watch-dlya-bega.html` | `site_apple_watch_beg` |
| `puls-zapyastie-ili-nagrudnyj.html` | `site_puls_datchik` |
| `garmin-connect.html` | `site_garmin_connect` |
| `trenirovki-po-pulsu.html` | `site_hr_training` |
| `trenirovki-po-plavaniyu.html` | `site_swim` |
| `trener-v-telegram.html` | `site_telegram` |
| `dnevnik-trenirovok.html` | `site_diary` |
| `silovye-trenirovki.html` | `site_strength` |
| `beg-10-km.html` | `site_10k` |
| `kak-sostavit-plan-trenirovok.html` | `site_howplan` |
| `trenirovki-zimoj.html` | `site_winter` |
| `vosstanovlenie-posle-trenirovki.html` | `site_recovery` |
| `forma-i-ustalost.html` | `site_fatigue` |
| `strava-relative-effort.html` | `site_strava_relative_effort` |
| `strava-fitness-freshness.html` | `site_strava_fitness_freshness` |
| `strava-gap.html` | `site_strava_gap` |
| `fitbit-readiness-score.html` | `site_fitbit_readiness` |
| `fitbit-sleep-score.html` | `site_fitbit_sleep_score` |
| `fitbit-active-zone-minutes.html` | `site_fitbit_azm` |
| `samsung-energy-score.html` | `site_samsung_energy_score` |
| `zwift.html` | `site_zwift` |
| `404.html` | `site_404` (страница общая на оба языка — единственное место без языкового признака) |

**Всего 317 меток — пересчёт 31.12.2026 замером по дереву** (`?start=site_…` по всем `*.html`, кроме `preview/ source/ drafts/ carousels/ stories/`): 310 прежних плюс семь у партии «чужие баллы». Ни одна метка не повторяется в двух файлах и ни одна не делится между языками — проверено тем же прогоном.

🔴 **Предыдущая строка здесь говорила «всего 184» и была пересчитана 22.12.2026 — за девять дней число отстало на 126.** Причина не в ошибке счёта, а в том, что метка заводится вместе со страницей, а эта строка правится отдельным действием, про которое легко забыть. Правило дома: **выпустил страницу — дописал строку в таблицу выше и пересчитал итог замером**, той же командой, а не прибавлением в уме. Это ровно та же колонка «сверено с кодом», что у очереди выпуска и у разделов `docs/product-text.md`, и заведена по той же причине: документ без даты и способа замера читается как состояние, а является историей.

**Правка 18.12.2026 — главная разъехалась на две страницы.** Длинный рассказ уехал с `/` на `/how/` (и `/en/how/`), и метки уехали вместе с ним: `site_doors` и `site_tiers` теперь живут как `site_how_doors` и `site_how_tiers`. На короткой главной появились `site_athlete` (карточка атлета) и `site_band` (красная полоса перед вопросами), исчезла `site_sticky` — липкой панели на ней нет. Счёт сменился со 145 на 157: двенадцать новых меток и две ушедшие. Старые значения в выгрузке стартов не переименовывать — до 18.12 они означали ровно то, что написано в прошлой редакции этой карты.

## Прочие ссылки страницы

| Куда | Адрес |
|---|---|
| Оферта | `oferta.html` (английская — `en/terms.html`) |
| Политика ПДн | `privacy.html` (английская — `en/privacy.html`) |
| Почта | `hello@fizkult.ai` |

## Что осталось долгом

- **Чего метка не знает — это что человек сделал дальше.** `acquisition_source` отвечает на вопрос «откуда пришёл», и только на него. Сравнить двери по доходимости до оплаты можно лишь разрезав по этой колонке на стороне продукта; своего счётчика у сайта нет.
- **Список правил именования в докстроке `onboarding/acquisition.py` не знает про тип `site_`** — там перечислены `reels_`, `promo_`, `club_`, `coach_invite_`, `organic`. Сам код такую метку принимает (белого списка нет), но докстрока прямо требует: третий тип кампании — новая строка в этом списке, а не синоним внутри кода. Отдать деву строкой.
