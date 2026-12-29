PAGE = {
  "slug": "coros-evolab",
  "lang": "en",
  "alt": "coros-evolab",
  "date": "2026-12-29",
  "modified": "2026-12-29",
  "title": "COROS EvoLab: what it is, and where COROS contradicts itself",
  "desc": "EvoLab is one name over nine numbers built from heart rate and time. What each one is, the gate on the running half, how it differs from Garmin — and four places where two live COROS help articles give different numbers for the same metric. With article IDs, so you can check.",
  "ogdesc": "COROS builds training load from heart rate and time and publishes its windows as numbers. Garmin builds it from oxygen debt and publishes no window. And the COROS help centre gives three different thresholds for unlocking the same metrics.",
  "kicker": "FIZKULT.AI · COROS and EvoLab",
  "h1": "COROS EvoLab: what it is, and where COROS contradicts itself",
  "lead": "EvoLab is not a screen and not a score. It is the umbrella name COROS puts over everything its watches work out about you, from the load of one session to a marathon-equivalent rating. What makes it hard to hold in your head is not complexity — it is that the COROS help centre keeps one article per watch generation, never retires the old ones, and the numbers inside them disagree. Open two live pages today and you will read two unlock thresholds, two recovery scales and two different names for the same four running abilities. This page lays out what is in EvoLab and what it is computed from, shows exactly where the documentation forks, and compares COROS to Garmin only where both companies publish a formula. Every COROS article is named by its ID so you can open it yourself.",
  "about": ["COROS", "COROS EvoLab", "Training load"],
  "router": [
    ("#short", "Short answer", "what EvoLab is, in one block"),
    ("#inside", "What is inside", "nine metrics and where each one lives"),
    ("#trimp", "The sentence it rests on", "load is heart rate times time"),
    ("#status", "Three numbers of status", "42 days, 7 days and the fraction"),
    ("#gate", "The gate on the running half", "25 minutes, and three different keys"),
    ("#forks", "Where COROS disagrees with COROS", "four live contradictions, with article IDs"),
    ("#garmin", "COROS and Garmin", "only where both publish a formula"),
    ("#limits", "What COROS declines to do", "climate, trail, treadmill, no heart rate"),
    ("#fizkult", "What leaves COROS", "the bridges, the AI connector, our doors"),
  ],
  "body": """  <h2 id="short">Short answer</h2>
  <div class="answer">
    <p><b>EvoLab is an umbrella name, not a screen.</b> Under it sit session load, three numbers of training status, a recovery percentage, race predictions for four distances, VO2 Max, a running fitness rating, threshold zones, a training effect score and a focus label — all computed from heart rate, pace and time.</p>
    <p><b>The base of the pyramid is Training Load, and COROS names the method outright: TRIMP.</b> Load is a function of how high your heart rate sat and for how long. Base Fitness over 42 days, Load Impact over 7 days and the ratio between them all grow from that one definition.</p>
    <p><b>The running half does not switch on by itself.</b> It needs an outdoor run in Run or Track Run mode, 25 continuous minutes, above a heart-rate threshold — then one such run every 90 days to keep it alive. Three live COROS articles state that threshold three different ways.</p>
  </div>

  <h2 id="inside">What is actually inside EvoLab</h2>
  <p>Write out everything COROS files under EvoLab and you get nine metrics, in three groups: what is happening to your load, what is happening to you, and what happened in one session.</p>
  <div class="scroll">
  <table>
    <tr><th>Metric</th><th>What COROS says it is</th></tr>
    <tr><td><b>Training Load</b></td><td>The load of one session, scored by TRIMP from heart rate and time. Every activity recorded with heart rate gets a score and a Low / Medium / High label on a personalised scale.</td></tr>
    <tr><td><b>Base Fitness</b></td><td>Training load accumulated over the last 42 days. The long window.</td></tr>
    <tr><td><b>Load Impact</b></td><td>The same over the last 7 days. The short window.</td></tr>
    <tr><td><b>Intensity Trend</b></td><td>Load Impact divided by Base Fitness. COROS calls the bands of this ratio "fatigue zones" — this is the needle that reads Optimized or Excessive.</td></tr>
    <tr><td><b>Recovery</b></td><td>A readiness percentage, described as a combination of Base Fitness, Training Load and remaining energy since your last exercise.</td></tr>
    <tr><td><b>Race Predictor</b></td><td>Time and pace for 5k, 10k, half and full marathon, from the past six weeks of training.</td></tr>
    <tr><td><b>VO2 Max</b></td><td>An estimate from heart rate and pace on recent outdoor runs.</td></tr>
    <tr><td><b>Running Fitness</b></td><td>"Represents your marathon performance", broken into four abilities — which two live articles name differently. Two other live articles still call the whole thing Marathon Level.</td></tr>
    <tr><td><b>Training Effect and Focus</b></td><td>The verdict on one session: aerobic and anaerobic effect from 0 to 5.9, plus a direction label — Easy, Base, Tempo, Threshold, VO2 Max or Anaerobic.</td></tr>
  </table>
  </div>
  <p>One piece sits apart and matters more than it looks: EvoLab proposes your threshold heart-rate zones and six threshold pace zones itself, and those are what the watch uses by default until you replace them by hand.</p>

  <h2 id="trimp">The one sentence everything rests on</h2>
  <p>Every scoring system has a single place where physiology turns into a number. In COROS that place is Training Load, and the help centre names the method without hedging: each workout tracked with a COROS device gets a score based on training impulse — TRIMP — "a well-established method of quantifying training load using heart rate and workout time". More time and more intensity mean a bigger score, and because the unit is the same for every sport, a swim and a ride land on one scale. On top of that COROS recommends a weekly load target on a 3:1 cycle: three weeks of increased load, then a fourth with a lower recommendation.</p>
  <p><b>One limit follows, and COROS names it itself.</b> The score goes to "every activity tracked with heart rate data". No heart rate, no load: a gym session without a strap, a pool swim where the watch lost the signal, a ride recorded with power and no heart rate — none of them add anything to Base Fitness. That is not a bug, it is the direct consequence of choosing TRIMP.</p>
  <p><b>The second consequence is subtler, and it answers the commonest complaint about COROS.</b> TRIMP weighs heart rate against your zones, and EvoLab sets those zones itself from its own threshold estimate. So the same run earns a different score before and after your zones move. COROS says so in its fitness-test article: after the test, Base Fitness may change noticeably, because the test produces a new threshold pace, a new threshold heart rate and a new maximum, and load is measured against zones. If Base Fitness jumped the day you took the test, nothing happened to your fitness — the ruler changed.</p>

  <h2 id="status">Three numbers of status: 42 days, 7 days and the fraction</h2>
  <p>Training status rests on two rolling averages and one division: it "is calculated based on a rolling average of 7 days and 42 days, and tells you how effective your most recent training was". Base Fitness is the load your body has been under for 42 days, Load Impact the same for 7, and Intensity Trend the quotient — above 100 per cent means the short window is heavier than the long one.</p>
  <p>The older EvoLab article puts numbers on the edges: Excessive at 150 per cent and above, Optimized 100 to 149, Maintaining 80 to 99, Resuming or Performance 50 to 79, Decreasing 0 to 49. It also says what the bands are for — stay in Optimized to build, taper into Performance for race day: "The concept of tapering is to take your body from the optimized zone to the performance zone." That is COROS describing its own needle as a tapering instrument, and it is the most useful thing it says about it.</p>
  <p><b>Now the thing worth noticing about the construction.</b> Both inputs are load, and only load. Sleep, overnight heart rate and heart-rate variability play no part in any of the three. COROS measures all of them and shows them elsewhere — they are simply not in this definition. That is not a complaint; it is the property that tells you how to read the needle. COROS training status answers "what have I done to myself with training", not "what state am I in this morning".</p>

  <h2 id="gate">The gate on the running half: 25 minutes, and three different keys</h2>
  <p>Load, status and recovery compute from your first session. The running metrics — Running Fitness, race predictions, VO2 Max, threshold pace and threshold heart rate — wait behind a gate. The dedicated article is the one to trust here, because it is the only one that shows the arithmetic.</p>
  <div class="scroll">
  <table>
    <tr><th>Condition</th><th>How COROS words it</th></tr>
    <tr><td>Mode</td><td>Run or Track Run only, outdoors. Trail Run does not count toward the rating — stated separately in the activity-modes article.</td></tr>
    <tr><td>Length</td><td>At least 25 minutes without pausing. The algorithm needs a continuous segment; any stop breaks it.</td></tr>
    <tr><td>Intensity</td><td>"(65% Heart Rate Reserve) + (Resting Heart Rate)". Worked example in the same article: resting 50, maximum 180, reserve 130, so you must run at 135 bpm or above.</td></tr>
    <tr><td>Keeping it alive</td><td>One qualifying 25-minute outdoor Run or Track Run at least once every 90 days — a rolling window.</td></tr>
    <tr><td>Two more from the troubleshooting list</td><td>Hold pace and heart rate stable; "major spikes or drops" stop the calculation. And check the maximum heart rate in your profile — too high or too low and the intensity condition becomes impossible or trivial.</td></tr>
    <tr><td>Alternative</td><td>The guided Running Fitness Test, 25 to 40 minutes, unlocks the same metrics at once.</td></tr>
  </table>
  </div>
  <p><b>Here the documentation forks, and on the single number people most want.</b> The dedicated article says 65 per cent of heart rate reserve plus resting heart rate. The current-generation Fitness Metrics article says "65% max heart rate reserve", a phrase that collapses two different quantities into one. The Progress Page article says "25 min run or longer at 60% max heart rate or higher unlocks EvoLab". For the runner in the worked example — resting 50, maximum 180 — those readings mean 135 bpm, something ambiguous, and 108 bpm. A 27-beat spread on an official threshold.</p>
  <p><b>The practical conclusion is in none of them.</b> Someone who only runs trails, or only runs intervals with full stops between reps, can go months without a single running metric and decide the watch is broken. Nothing is broken; the gate was never cleared. One steady half-hour in Run mode settles it — and if you are near the line, use the strictest reading, because clearing the strictest clears all three.</p>

  <h2 id="forks">Where COROS disagrees with COROS</h2>
  <p>This section usually gets skipped and it is the most useful one: it tells you which numbers you can build on. COROS writes a help article per watch generation and does not retire the old ones, so two official descriptions of the same metric are live on the same day. All four forks were read on 29 December 2026; the article IDs are in the sources block.</p>
  <div class="scroll">
  <table>
    <tr><th>Metric</th><th>One live article says</th><th>Another live article says</th></tr>
    <tr>
      <td><b>Recovery bands</b></td>
      <td>EvoLab: 0 to 29 per cent "please rest", 30 to 89 "ready for easy training", 90 to 100 "ready for hard training".</td>
      <td>Fitness Metrics: 0 to 19 Exhausted, 20 to 69 Fatigued, 70 to 89 Normal, 90 to 100 Fresh. A third page names four states — Fresh, Rested, Fatigued, Exhausted — with no percentages, and "Rested" appears nowhere else.</td>
    </tr>
    <tr>
      <td><b>The score for one run</b></td>
      <td>EvoLab: Running Performance, scale 80 to 120 per cent, five levels, needs a run longer than 10 minutes.</td>
      <td>Fitness Metrics: Efficiency Score, same 80 to 120 scale, needs 7 minutes, intervals of at least 3 minutes, and heart rate between 65 and 95 per cent of maximum throughout.</td>
    </tr>
    <tr>
      <td><b>Intensity Trend</b></td>
      <td>EvoLab: five fatigue zones with percentages on the edges.</td>
      <td>Fitness Metrics: "a 6-point scale" — then lists five labels, with Maintaining, the 80 to 99 band, missing. No percentages anywhere.</td>
    </tr>
    <tr>
      <td><b>The four running abilities</b></td>
      <td>Progress Page: "Base, Endurance, speed and Sprint", calling Running Fitness an "upgrade from Marathon Level".</td>
      <td>Fitness Metrics: "Endurance, Threshold, Speed, and Sprint". Base is gone, Threshold has appeared.</td>
    </tr>
  </table>
  </div>
  <p><b>A fifth fork is about the name rather than a number.</b> COROS renamed Marathon Level to Running Fitness and the app shows the new name — two live help articles still use the old one. The climate article says EvoLab ignores climate when calculating "the Race Predictor, Marathon Level, Running Efficiency, or other EvoLab metrics"; the activity-modes article says "Trail Run activities do not impact Marathon Level". Search the help centre for Running Fitness and you will find neither rule. <i>Our conclusion, not a COROS statement:</i> when a metric has two names, search both before deciding the documentation is silent.</p>
  <p><b>What to do with this.</b> Treat no version as the real one. Open the article whose title carries your watch model and stay inside it, and check any number you intend to act on in the app on your own device. The gap between two descriptions usually marks the gap between two watch generations, not a mistake.</p>

  <h2 id="garmin">COROS and Garmin: only where both publish</h2>
  <p>The tempting line is that Base Fitness is CTL and Intensity Trend is ACWR, and half the discussion of COROS ends there. Matching names and matching quantities are different things. The table carries only what each company states in its own manual; where one is silent, the cell says so. The Garmin side is the fenix 8 Series Owner's Manual, read on 29 December 2026.</p>
  <div class="scroll">
  <table>
    <tr><th>Question</th><th>COROS</th><th>Garmin</th></tr>
    <tr>
      <td><b>What load is computed from</b></td>
      <td>TRIMP: heart rate and workout time. Named outright.</td>
      <td>Acute load — "a weighted sum of your excess post-exercise oxygen consumption (EPOC) for the last several days". A different physiological model.</td>
    </tr>
    <tr>
      <td><b>Short window</b></td>
      <td>7 days, as a number.</td>
      <td>"The last several days". No number in the manual.</td>
    </tr>
    <tr>
      <td><b>Long window</b></td>
      <td>42 days, as a number.</td>
      <td>Chronic load appears in the load-ratio definition and is never defined on its own. No window given.</td>
    </tr>
    <tr>
      <td><b>Short over long</b></td>
      <td>Intensity Trend, in per cent: Optimized 100 to 149, Excessive from 150.</td>
      <td>Load ratio, as a multiple: Low below 0.8, Optimal 0.8 to 1.4, High 1.5 to 1.9, Very High 2.0 and above — and only after two weeks of training.</td>
    </tr>
    <tr>
      <td><b>The daily state number</b></td>
      <td>Recovery: Base Fitness, Training Load and remaining energy since your last exercise.</td>
      <td><a href="/en/garmin/training-readiness">Training Readiness</a>. Seven inputs: last night's sleep score, recovery time, HRV status, acute load, sleep history over three nights, stress history over three days, dive history over 24 hours. Recalculated continuously through the day.</td>
    </tr>
    <tr>
      <td><b>Heat and altitude</b></td>
      <td>Explicitly not considered, with an article explaining the refusal.</td>
      <td>A separate mechanism with its own correction — see <a href="/en/garmin/heat-altitude-acclimation">heat and altitude acclimation</a>.</td>
    </tr>
  </table>
  </div>
  <p><b>First, the unit of load.</b> TRIMP accumulates time spent at a heart rate, weighted by intensity. EPOC is a modelled estimate of the oxygen the body takes on after the work is done. On a long steady run they land in a similar order of magnitude; on short, very intense work they diverge, because the oxygen-debt model is the more sensitive to brief peaks. That is <i>our conclusion</i> from how the two are defined — neither manufacturer publishes a comparison, and no conversion rate exists. The other side in detail: <a href="/en/garmin/training-load">Garmin training load</a>.</p>
  <p><b>Second, the edges of the bands.</b> Garmin's Optimal opens at 0.8 — a week lighter than your usual month is still normal. The COROS Optimized band opens exactly at parity; below that is Maintaining. And at 1.5, where Garmin says "High", a description, COROS says "Excessive", a judgement. <i>Our conclusion:</i> COROS drew its scale for the athlete building fitness and watching the increase, Garmin for the athlete watching not to overdo it. Same arithmetic, different editorial stance, and nothing in your own data can settle which is right — neither company publishes what the edges were chosen from.</p>
  <p><b>Third, the real difference.</b> Garmin's daily number mixes training with the body — sleep, HRV and stress sit next to load, and the number moves during the day. The COROS Recovery description names only load, Base Fitness and remaining energy; the watch measures overnight heart rate, HRV and sleep, they are just not in this definition. So the COROS number speaks first about what you have trained, and a bad night does not move it directly. One last line, the one about stability: "The VO2 Max estimates from EvoLab are much more stable than those offered by other brands." That is a manufacturer's statement about itself with no measurement beside it, and a number can barely move and still sit in the wrong place. We repeat it as the COROS position, not as fact; the <a href="/en/garmin/vo2max">Garmin estimate</a> is built differently and carries its own caveats.</p>

  <h2 id="limits">What COROS declines to do</h2>
  <p><b>Climate is not taken into account at all, and that is a decision rather than a gap.</b> Accurate inclusion, says the article devoted to the refusal, would need wind, dew point, wet-bulb temperature, precipitation, cloud coverage and heat measured in the precise location of your run — shade against sun, hilltop against valley. It would need a "standard" climate to compute against, while COROS users live in every climate on earth. And people acclimate differently. The article closes: "We always say that we would rather provide no data than inaccurate data." Practically, a marathon prediction issued in January silently assumes ideal conditions, not the weather on your start line.</p>
  <p><b>Trail does not feed the running rating</b> — stated outright, so for a mountain runner half a season does not exist as far as the rating is concerned. The load still counts: a footnote on the same article says that once EvoLab is unlocked, every run mode feeds Training Load, Base Fitness and fatigue. Trail builds your base and never moves your level.</p>
  <p><b>Indoor runs are modelled, not measured.</b> In Indoor Run mode the watch turns GPS off and estimates pace and distance from cadence, with what COROS calls a cadence-pace model, recalibrated when you correct the distance afterwards. Treadmill distance from a COROS watch is a model output — worth labelling as such before you compare it with an outdoor run. And, from the TRIMP section: a session recorded without heart rate contributes nothing to training load at all.</p>

  <h2 id="fizkult">What leaves COROS, and what does not</h2>
  <p><b>Plainly first: we do not connect to COROS directly.</b> Checked against the product source on <span class="mono">origin/main</span>, not from memory. The product keeps two lists of devices it can open a door to — one open to everyone, one behind a named allowlist. Open: Garmin, Zwift, Google Health, Apple Health. Gated: Wahoo, Peloton, Hammerhead, Polar, WHOOP. COROS is in neither. If you cannot find a "connect COROS" button, it is not because you missed it. What that does not mean is that a COROS owner has nothing here: there are three routes in, and two are open to everybody.</p>
  <div class="scroll">
  <table>
    <tr><th>Route</th><th>How it works</th><th>The gate</th></tr>
    <tr>
      <td><b>Via Apple Health</b></td>
      <td>The COROS app exports to Apple Health — a setting inside COROS itself: Profile, Setting, 3rd Party Apps, Data Sync, Apple Health. We connect to Apple Health with our own link.</td>
      <td>Open to everyone, no allowlist. After that, HealthKit permissions on your iPhone decide: whatever you have not granted does not arrive, and a refusal looks from our side exactly like an empty result.</td>
    </tr>
    <tr>
      <td><b>Via Health Connect on Android</b></td>
      <td>Health Connect is listed among the third-party services COROS supports. We connect to Google Health through a separate door.</td>
      <td>Open to everyone since 5 December 2026 — no flag, no member list, no plan requirement. One caveat we would rather state than hide: this door has a pause switch the owner can throw from the server environment, and when it is thrown the button is simply not drawn. The bot always shows the true state of your own button.</td>
    </tr>
    <tr>
      <td><b>A FIT file</b></td>
      <td>COROS lets you export a workout as a file. We have a <span class="mono">/fit</span> command and accept a file sent into the chat. What that path actually reads is the summary of one finished session — sport, start and end, distance, moving time, average and maximum heart rate, elevation gain. It does not read laps or per-second channels: those are parsed by a different reader, the one that receives the file from a provider rather than from you. Coordinates are deliberately not read.</td>
      <td>The narrowest of the three. File import runs as a closed pilot behind a named list of participants; off the list, the command says so honestly. There is also a 5 MB ceiling per file.</td>
    </tr>
  </table>
  </div>
  <p><b>What travels the Apple Health bridge matters more than the fact that a bridge exists, and the honest answer is narrower than you would hope.</b> The COROS article names the exported types one by one: cycling distance, heart rate, sleep analysis, steps, swimming distance, and walking and running distance. Six types, and a workout record is not among them — that bridge carries your days and your nights rather than your sessions. For Health Connect, COROS lists the service as supported but publishes no list of types, so we will not tell you what arrives; try it in the free week rather than take our word for something nobody has measured. What definitely does not travel either bridge is the EvoLab verdicts: Base Fitness, Load Impact, Intensity Trend, Running Fitness, race predictions and the recovery percentage are not on the list, and not inside a FIT file either, which holds the record of a session rather than the ratings built on top of it.</p>
  <div class="box">
    <p class="lbl">One route that does carry the verdicts, and it is not ours</p>
    <p class="mono">COROS MCP → Claude or ChatGPT · VO2 Max · Running Fitness · race predictions · recovery status · threshold pace and zones</p>
    <p class="note">Since the September 2026 update COROS publishes its own connector for AI tools. Through it an AI chat can query activity records, lap and segment data, sleep, daily heart rate, HRV, stress and resting heart rate, weekly Training Load, and the outputs above. FIT file requests are capped at 50 a day and COROS recommends a paid AI subscription. It is a good thing and worth knowing about — and it answers a different question from ours. It replies when you open a chat and ask. Nobody writes to you at 05:30 because your resting heart rate has been off your usual for three mornings.</p>
  </div>
  <p><b>That shape is a property, not anyone's shortcoming.</b> Your recordings are raw material; EvoLab numbers are what COROS computed from that material by its own rules, and arriving here the same recordings become raw material for ours. So <i>our conclusion</i>: do not expect our numbers to match the COROS app. They are different quantities with similar-sounding names. Our readiness score is published whole instead — heart-rate variability 0.30, training-load balance 0.20, stress 0.20, resting heart rate 0.15, sleep duration 0.15. Fifty points on a component means "exactly your usual"; twenty-five points is one robust standard deviation of your own history, not a table by age. A missing component has its weight redistributed; if fewer than two survive, there is no number and the line is not printed. One ingredient is in there that the COROS recovery percentage does not name: training-load balance, which is to say your own sessions.</p>
  <p><b>And one thing that works with no connection at all.</b> Write to the coach "I have a COROS watch" and the code notices by itself and offers a Remember button. The entry is created by your tap, not by the model, and its text is your own words. The pattern lives in the source and reads English as well as Russian; it wants a personal marker and at least fifteen characters, so "I use a COROS" is a shade too short and "I have a COROS watch" is not. During onboarding there is a matching honesty: asked what you record with, you can answer with a different watch, and the list behind it names COROS. It leads to no link — it is recorded, so nobody is nudged into signing in to somebody else's account because a similar button sat next to it. Coach chat is open during the trial week, on Basic and on Pro.</p>
  <p><b>What to assemble right now, if you own a COROS.</b> Turn on export to Apple Health or Health Connect inside the COROS app and connect the matching door here — both open, neither asks for a list. Sleep, heart rate, steps and distance will flow. Your EvoLab numbers stay in the COROS app: read them there, read ours here, and do not try to add one to the other.</p>
""",
  "faq": [
    ("What is COROS EvoLab, in plain words?",
     "The umbrella name for all of the analysis COROS does. Under it sit session training load, three numbers of training status, a recovery percentage, race predictions for four distances, VO2 Max, a running fitness rating, threshold zones and a per-session verdict. There is no screen called EvoLab — there is a set of metrics, all computed from heart rate, pace and time."),
    ("What does COROS compute training load from?",
     "From heart rate and the duration of the session, by TRIMP — the help centre says so outright. One limitation follows directly: only a workout with recorded heart rate gets a load score, so a session without heart rate adds nothing to your 7-day Load Impact or your 42-day Base Fitness."),
    ("Why do I have no VO2 Max, no race predictions and no running fitness rating?",
     "Most likely the unlock condition has not been met. You need at least one outdoor run in Run or Track Run mode, at least 25 minutes with no pauses, at a heart rate of 65 per cent of your heart rate reserve plus your resting heart rate. Trail Run does not count. The guided Running Fitness Test unlocks the same metrics immediately."),
    ("Why do different COROS pages give different unlock thresholds?",
     "Because COROS writes one help article per watch generation and does not retire the old ones. Three live pages state the running unlock three ways: 65 per cent of heart rate reserve plus resting heart rate, 65 per cent of max heart rate reserve, and 60 per cent of maximum heart rate. For a runner with a resting rate of 50 and a maximum of 180 the first means 135 bpm and the third means 108. Clear the strictest and you have cleared all of them."),
    ("I am running, but my metrics stopped updating. Why?",
     "COROS updates the running metrics on a rolling 90-day window, so you need at least one qualifying 25-minute outdoor Run or Track Run inside it. The other common cause is pausing: the algorithm needs a continuous 25-minute segment, which is why eight by 400 with full stops between reps can leave the metrics untouched."),
    ("Is Base Fitness the same as CTL, or as Garmin chronic load?",
     "You cannot write that without proof, and the proof does not exist. The windows differ: COROS states 42 days as a number, while the Garmin manual never names a window for chronic load at all. The raw material differs: COROS load is heart rate and time by TRIMP, Garmin acute load is described as a weighted sum of excess post-exercise oxygen consumption. Similar question, different means, and no conversion rate between them."),
    ("Why does COROS ignore heat and altitude in its predictions?",
     "A deliberate refusal with an article of its own. Accurate inclusion would need wind, dew point, wet-bulb temperature, precipitation and cloud coverage measured in the precise location of your run; a standard climate to compute against, while COROS users live in every climate; and it would still run into the fact that people acclimate differently. COROS sums it up as preferring to give no data rather than inaccurate data. Practically, a race prediction assumes ideal conditions."),
    ("Can I connect COROS to FIZKULT.AI directly?",
     "No. As of 29 December 2026 COROS appears neither in the list of devices open to everyone nor in the list behind an allowlist — checked against the product source. There is no connect COROS button on the Devices and data screen, and we would rather say that than let you hunt for one."),
    ("Then how does a COROS owner use FIZKULT.AI?",
     "Three routes. Turn on export to Apple Health inside the COROS app and connect Apple Health here, a door open to everyone. On Android, the same through Health Connect and our Google Health door, open to everyone since 5 December 2026. Or send a FIT file, though file import is still a closed pilot behind a named list, with a 5 MB ceiling per file."),
    ("Will my Base Fitness and Running Fitness rating arrive in FIZKULT.AI?",
     "No. The COROS article lists exactly what it exports to Apple Health: cycling distance, heart rate, sleep analysis, steps, swimming distance, and walking and running distance. The EvoLab verdicts are not on that list, and not inside a FIT file either — a FIT file holds the record of a session. We compute our own numbers from your recordings and we will not put somebody else's label on them."),
    ("COROS has its own AI connector now. Why would I need you?",
     "The COROS connector is genuinely useful and it does reach the EvoLab outputs, which our bridges do not. It also answers a different question: it replies when you open a chat and ask, it needs a paid AI subscription, and FIT file requests through it are capped at fifty a day. We write in the morning without being asked, we hold your own baselines rather than a table, and we say when something has moved. Use both if you like."),
    ("What do I see on my plan?",
     "The first seven days are full Pro. After that, Light at 299 roubles, Basic at 499 or Pro at 999 for 30 days. Connecting Apple Health or Google Health does not depend on your plan at all. Coach chat, which is where the watch you own gets remembered, is open during the trial week, on Basic and on Pro."),
  ],
  "sources": 'Everything here about COROS comes from the manufacturer\'s own documentation, read in full on 29 December 2026. COROS support pages are shielded from automated readers — <span class="mono">support.coros.com/hc/en-us</span> answers 403 to robot and browser-style fetcher alike — so the text was read through the open Help Center API on the same domain, which returns article ID, title, edit date and body. Control shot fired there too: a made-up article ID answers 404 with <span class="mono">RecordNotFound</span>, so a 200 on a real ID means that article and not a soft fallback. Articles by ID, with what each one supports: <b>4410520934676</b> "EvoLab" (edited 23 Nov 2026) — the composition of EvoLab, Base Fitness, Load Impact and Intensity Trend, the five fatigue zones with percentages, recovery bands 0–29 / 30–89 / 90–100, Running Performance on an 80–120 scale with a 10-minute floor, TRIMP as the load method, the tapering sentence and the VO2 Max stability claim; <b>25082295795604</b> "Fitness Metrics" (23 Nov 2026) — the current-generation edition of the same quantities: the 3:1 load cycle, the six-point Intensity Trend scale that lists five labels, recovery bands 0–19 / 20–69 / 70–89 / 90–100, Efficiency Score with its 7-minute floor and 65–95 per cent corridor, the unlock phrased as "65% max heart rate reserve", the abilities named Endurance, Threshold, Speed and Sprint, and the Training Effect and Focus labels; <b>360061448611</b> "How to Receive and Update Running Fitness Metrics" (edited 6 Feb 2026, updated 17 Dec 2026) — the unlock arithmetic "(65% Heart Rate Reserve) + (Resting Heart Rate)" with the 50/180/135 bpm example, the continuous 25 minutes, the rolling 90-day window and the troubleshooting causes; <b>15284442160532</b> "Progress Page" (23 Nov 2026) — the unlock phrased as "60% max heart rate", Running Fitness as an "upgrade from Marathon Level" with abilities named Base, Endurance, speed and Sprint, and four recovery states without percentages; <b>4408407586964</b> "Why EvoLab Doesn\'t Consider Climate" (23 Nov 2026) — the refusal, its reasons and the closing line; <b>4409122319892</b> "Run vs Indoor Run vs Trail Run - Explained" (updated 27 Dec 2026) — Trail Run not affecting Marathon Level, the footnote that every run mode still feeds load, and the cadence-pace model behind Indoor Run; <b>360041549551</b> "Connecting Apple Health with COROS App" (updated 26 Dec 2026) — the export path and the six exported types; <b>360040256531</b> "Supported 3rd Party Apps" (updated 28 Dec 2026) — Health Connect among supported services; <b>50841795180948</b> "Connect Your COROS to AI" (updated 25 Dec 2026) — the COROS connector, what it can query, the 50-file daily cap and the recommended paid AI subscription. The Garmin side is the fenix 8 Series Owner\'s Manual, opened directly on 29 December 2026: the Acute Load topic (<span class="mono">GUID-AEDB0872-…-2239734B59E8</span>) for the EPOC definition, the "last several days" wording and the load-ratio edges 0.8 / 1.4 / 1.5 / 1.9 / 2.0; the Training Readiness topic (<span class="mono">GUID-C21BE0C8-…-2E0E2DDDB372</span>) for the seven inputs; the Training Status topic (<span class="mono">GUID-44C7BB4B-…-8A6AABB94807</span>). All three open; a made-up GUID in the same folder answers 404. <b>Our own conclusions, which no manufacturer publishes,</b> are marked in the text with the words "our conclusion": that TRIMP and EPOC diverge on short intense work, that the band edges are an editorial stance rather than a measurement, the advice to clear the strictest of the three unlock readings, the advice to search both names of a renamed metric, and the point that our numbers and COROS numbers are not meant to match. What we did <b>not</b> claim: that Base Fitness equals CTL or Garmin chronic load; that Garmin chronic load runs over 28 days, since that number is not in the manual; that COROS VO2 Max really is steadier than other brands, since that is a manufacturer\'s statement about itself with no published measurement; and what travels the COROS Health Connect bridge, since COROS publishes no list of types for it. Everything about FIZKULT.AI is <b>checked against the product source on 29 December 2026</b>, branch <span class="mono">origin/main</span> at <span class="mono">c9b03487c</span>: both device lists and the absence of COROS from each, the open Apple Health and Google Health doors and the environment switch that can pause the latter, the named-list pilot and the 5 MB ceiling on FIT import, the seven channels the file reader takes and its refusal to read coordinates, the onboarding answer that names COROS, the rule behind the Remember button including its fifteen-character floor and its English pattern, the five components and weights of our readiness score with the rule that fewer than two means no number, and the plans in which coach chat is open. Prices are from our <a href="/en/pricing">pricing page</a> on the same date. <span class="note">FIZKULT.AI is an independent service. COROS, Garmin, Apple, Google, Claude and ChatGPT are marks of their owners; we are not affiliated with them and not endorsed by them.</span>',
  "cta_h2": "Train with COROS, think it through with a coach",
  "cta_body": '<p>Seven days of full Pro. We do not connect to COROS directly and we say so plainly — but the bridge through Apple Health or Health Connect is open to everyone, with no lists and no approvals: sleep, heart rate, steps and distance will flow. What starts after that is the part the watch app does not do. Your records line up in one row and get measured against your own baseline rather than a table, and every morning a letter arrives about what is going on with you. Tell the coach you have a COROS and it will remember.</p>',
  "start": "site_en_coros_evolab",
  "back_extra": ' &middot; <a href="/en/coros-marathon-level">COROS Marathon Level</a> &middot; <a href="/en/coros-recovery-timer">The COROS recovery timer</a> &middot; <a href="/en/coros-running-fitness-vo2max">COROS Running Fitness and VO2 Max</a> &middot; <a href="/en/coros-training-status">COROS Training Status</a> · <a href="/en/garmin/training-load">Garmin training load</a> · <a href="/en/garmin/training-status">Training status</a> · <a href="/en/pricing">Pricing</a>',
}
