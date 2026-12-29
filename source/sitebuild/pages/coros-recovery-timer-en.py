PAGE = {
  "slug": "coros-recovery-timer",
  "lang": "en",
  "alt": "coros-recovery-timer",
  "date": "2026-12-29",
  "modified": "2026-12-29",
  "title": "COROS recovery timer: what is in it, what COROS says is not, and why your watch model decides which scale you see",
  "desc": "The COROS recovery percentage is built from Base Fitness, Training Load and remaining energy — sleep, HRV, daily stress and muscular fatigue are excluded, in COROS's own words. Older models get a countdown with a 96-hour ceiling and a three-band scale; newer models get a four-band scale and no countdown at all. Both documents are live.",
  "ogdesc": "COROS publishes two different recovery scales and only one countdown — and which you see depends on which watch you bought. Eighteen live help pages, counted and named.",
  "kicker": "FIZKULT.AI · COROS",
  "h1": "The COROS recovery timer, and what it can reach",
  "lead": "The recovery percentage is the most tempting number on a COROS watch, because it looks like an answer to \u201ccan I train today\u201d. It answers a narrower question, and COROS says exactly which: the calculation takes your training balance and nothing else. Sleep, HRV, daily stress and muscular fatigue are named, in writing, as not part of it. What COROS does not say anywhere is that the number comes in two different versions, with two different scales and only one of them attached to a countdown — and that which version you get was decided when you chose your watch. We counted both families in its help centre and name the addresses below.",
  "about": ["COROS", "Recovery", "Training load"],
  "router": [
    ("#short", "The short answer", "what the percentage is actually about"),
    ("#two", "Two numbers, one name", "your watch model picks the scale"),
    ("#inputs", "What goes into it", "three inputs, named by COROS"),
    ("#blind", "What COROS says is not in it", "sleep, HRV, stress and muscles"),
    ("#curve", "The return curve and the 96-hour ceiling", "why the last percent is the slowest"),
    ("#permission", "Why it never forbids training", "and what a low number is really for"),
    ("#three", "Three different recoveries", "timer, heart rate recovery and zone one"),
    ("#coach", "What FIZKULT.AI computes instead", "five parts, named weights, your own baseline"),
  ],
  "body": """  <h2 id="short">The short answer</h2>
  <div class="answer">
    <p><b>The percentage is not a statement about your body. It is a training balance from a model.</b> COROS names the three inputs in one sentence: Base Fitness, Training Load, and remaining energy since your last exercise. Anything not on that list is not in the number.</p>
    <p><b>Sleep, HRV, daily stress and muscular fatigue are excluded, and COROS says so itself</b> — along with the reason it bothers to say it: listen to your body if you feel more or less fatigued than the widget suggests. All of those quantities exist on COROS watches; they just live in other metrics and do not flow into this one.</p>
    <p><b>Which scale you see depends on which watch you own.</b> Eleven help pages, one per older model, give a three-band scale and a countdown capped at 96 hours. Seven pages, one per newer model, give a four-band scale and never mention a countdown or a ceiling at all. Nothing on either page tells you the other exists.</p>
  </div>

  <h2 id="two">Two recovery numbers under one name</h2>
  <p>COROS writes its help centre one article per watch. That is a reasonable thing to do, and it has a cost nobody warns you about: when the wording changes, it changes for the models that got the new article and not for the rest. Recovery is where that shows most clearly.</p>
  <p>We pulled the complete English help centre through its API — 680 articles — and sorted every page that defines the recovery bands. They fall into two families, and the families disagree.</p>
  <div class="scroll">
  <table>
    <tr><th>Family</th><th>Which watches get it</th><th>How the scale is written</th><th>Countdown?</th></tr>
    <tr>
      <td><b>"EvoLab"</b><br>11 articles, updated 23 Nov – 28 Dec 2026</td>
      <td>VERTIX · VERTIX 2 · APEX · APEX Pro · APEX 2 · APEX 2 Pro · PACE 2 · PACE 3 · PACE Pro · NOMAD · DURA</td>
      <td>0% – 29%: Please rest<br>30% – 89%: Ready for easy training<br>90% – 100%: Ready for hard training</td>
      <td>Yes, with a stated ceiling of <b>96 hours or 4 days</b></td>
    </tr>
    <tr>
      <td><b>"Fitness Metrics"</b><br>7 articles, updated 23 Nov – 27 Dec 2026, plus the general "COROS Fitness Metrics Explained"</td>
      <td>PACE 4 · PACE 4 Pro · APEX 4 · VERTIX 4 · VERTIX 2S · KIPRUN GPS 500 · KIPRUN GPS 900</td>
      <td>0% – 19%: Exhausted; rest is recommended<br>20% – 69%: Fatigued<br>70% – 89%: Normal<br>90% – 100%: Fresh; ready for hard training</td>
      <td>No. Neither the countdown nor the 96-hour ceiling appears anywhere in these articles</td>
    </tr>
    <tr>
      <td><b>"Progress Page"</b><br>1 article, updated 23 Nov 2026</td>
      <td>App-level, no model named</td>
      <td>A third set of names with no percentages at all — Fresh, Rested, Fatigued, Exhausted — each paired with a suggested session type</td>
      <td>Not mentioned</td>
    </tr>
  </table>
  </div>
  <p><b>What actually differs, and what does not.</b> The top boundary is the same in both numeric families: 90% is where hard training becomes advisable. Below that they part company. Where one puts "Exhausted" at 19%, the other puts "Please rest" at 29% and then calls the whole span from 30% to 89% suitable for easy training. On a PACE 3 a reading of 25% says rest; on a PACE 4 the same 25% says "Fatigued", which is the middle of a four-band scale. <b>Same company, same metric, same week, two answers.</b></p>
  <p><i>Our conclusion, and it is the practical one:</i> there is no point arguing which scale is real — both are published by the manufacturer, right now. One rule survives in both, and it is the one to use. <b>Ninety and above: plan something hard. Below thirty: very easy or nothing. The wide middle means train, but not today's key session.</b> Everything else is wording, and the wording depends on your purchase.</p>
  <p><b>One more thing worth knowing about where the information lives.</b> The single article that tells you what the recovery number excludes — the one quoted in full further down — sits in the help centre's <b>Troubleshoot</b> section. You find it when you have already decided something is wrong. It is not linked from the model pages that define the number.</p>

  <h2 id="inputs">What actually goes into the calculation</h2>
  <p>COROS states it the same way across its materials, and the sentence is short: real-time Recovery is assessed based on a combination of your Base Fitness, Training Load, and remaining energy since your last exercise. Three inputs, all of training origin — your accumulated fitness, your accumulated load, and what the last session cost.</p>
  <div class="scroll">
  <table>
    <tr><th>Input</th><th>What it is</th><th>How it moves the number</th></tr>
    <tr><td><b>Base Fitness</b></td><td>Long-term accumulated training load, the 42-day rolling average</td><td>The higher it is, the more work your body carries as a matter of routine</td></tr>
    <tr><td><b>Training Load</b></td><td>Points from recent sessions, from time and intensity, scored against your heart rate zones</td><td>COROS states it plainly: accumulating more Training Load in a short period causes the percentage to decrease</td></tr>
    <tr><td><b>Remaining energy since your last exercise</b></td><td>Named exactly like that, with no mechanism given</td><td>This is why the number is lower right after a session than it is a day later</td></tr>
  </table>
  </div>
  <p><b>Because it is computed from zones, wrong zones break it.</b> COROS covers this case itself: if Recovery is consistently too low, always suggesting Exhausted, or consistently too high, always Normal or Fresh, you may need to adjust your heart rate zones — enter a known threshold heart rate in the app under Profile, Settings, Heart Rate Zones, or complete a Running Fitness Test to recalibrate. The logic is direct: recovery is computed from load, load is computed from zones, so bad zones break both at once.</p>

  <h2 id="blind">What COROS says is not in it</h2>
  <p>The most valuable sentence in COROS's entire recovery documentation reads: <i>Currently, other factors such as Sleep, HRV, Daily Stress, or muscular fatigue (rather than cardiovascular fatigue) are not part of the Recovery calculation, so it's important to listen to your body if you feel more or less fatigued than the Recovery widget suggests.</i></p>
  <p>That is not our complaint and not an inference from behaviour. It is the manufacturer's own warning, in its own help article, and it explains almost everything people find strange about this screen.</p>
  <div class="scroll">
  <table>
    <tr><th>Situation</th><th>What the number shows</th><th>Why</th></tr>
    <tr><td>Four hours of sleep, no training</td><td>High percentage, "Fresh"</td><td>Sleep is not an input</td></tr>
    <tr><td>A flight, a bad week, a deadline</td><td>No reaction</td><td>Daily stress is not an input</td></tr>
    <tr><td>Legs wrecked after a descent or a gym session</td><td>May well say you are ready</td><td>Muscular fatigue is named separately as excluded</td></tr>
    <tr><td>A cold coming on</td><td>No reaction</td><td>There is no such input at all</td></tr>
    <tr><td>Two hard sessions back to back</td><td>The percentage falls</td><td>That is exactly what it measures</td></tr>
  </table>
  </div>
  <p><b>And here is the part that makes this interesting rather than a complaint: COROS measures those things. It just keeps them somewhere else.</b> Overnight HRV is measured automatically every night you sleep in the watch, in ten-minute intervals, with a Normal Range built from five nights of your own data — available, by COROS's list, on PACE 2, PACE 3, PACE 4, PACE Pro, NOMAD, APEX Pro 1, APEX 2, APEX 2 Pro, APEX 4, VERTIX 1, VERTIX 2 and VERTIX 2S. A Sleep Score is built from six factors — total duration, deep sleep percentage, REM percentage, wakefulness, bedtime consistency and sleep stress — with bands of 0–59 Low, 60–79 Productive, 80–100 Optimal, on a model list that is again not the same list.</p>
  <p><i>Our conclusion:</i> COROS has not built one recovery number, it has built several separate ones and left the joining to you. The timer answers for the training half of fatigue. Overnight HRV and resting heart rate answer for the half that life outside training brings. The usual mistake is not reading the timer — it is reading only the timer.</p>

  <h2 id="curve">The return curve, and the 96-hour ceiling</h2>
  <p>Asking "what resets when the countdown ends" slightly misframes it. Nothing resets: the percentage climbs back. COROS describes the mechanics in one passage — accumulating load in a short period pushes the percentage down, and it will gradually increase back towards 100%, completely Fresh, if no new Training Load is accumulated. Then the detail most people have felt without reading: <i>if the Recovery percentage is already closer to 0%, it will increase rapidly at first, but the rate of recovery slows as the percentage approaches 100</i>.</p>
  <p><i>Our conclusion from that sentence:</i> the last percentage points cost more than the first. Going from 20% to 60% can take noticeably less time than going from 85% to 100%, and the feeling of "I am basically recovered but the number will not move" is the shape of the curve, described by the manufacturer, rather than a fault.</p>
  <p><b>What does not happen when the countdown ends.</b> Worth separating, because these blur together easily.</p>
  <div class="scroll">
  <table>
    <tr><th>Quantity</th><th>What the end of the countdown does to it</th></tr>
    <tr><td>Recovery percentage</td><td>It is the subject of the countdown: reaching 100% means Fresh</td></tr>
    <tr><td>Load Impact, the 7-day window</td><td>Nothing. It keeps its own window and remembers last week</td></tr>
    <tr><td>Base Fitness, 42 days</td><td>Nothing. That is the long memory, and the timer does not touch it</td></tr>
    <tr><td>Muscle soreness, lost sleep, illness</td><td>Nothing, and it could not: none of them is an input</td></tr>
  </table>
  </div>
  <p><b>The ceiling, in COROS's own words.</b> The countdown is designed to be used during a training block with a maximum recovery time set to 96 hours or 4 days. And immediately after, a paragraph worth a section of its own: do not be surprised if it tells you that you are ready to train hard again a few days after a 100-mile race, as most people will take an extended recovery following a goal race or a completed training block; listen to your body, take enough rest, and start using the recovery timer again when you are ready to kick off a new block.</p>
  <p><i>Our conclusion:</i> that is an unusually honest boundary for a manufacturer to draw. COROS marks the region where its number works — inside a training block — and the region where it does not — after a goal race. A timer whose ceiling is four days physically cannot tell you that you need ten: it has no such number. And if your watch is in the newer family, you do not even get the ceiling, because you do not get the countdown.</p>

  <h2 id="permission">Why it never forbids training</h2>
  <p>The commonest misreading of this screen is as a traffic light. COROS built it as something else and says so twice.</p>
  <p>First, plainly: typically you do not need to be fully recovered before you start the next training session, and you can schedule your training according to different Recovery recommendations. Second, more bluntly, in the EvoLab description: to get the best improvement to your fitness you will have to train with fatigue, but training when you are too tired can easily lead to injury.</p>
  <p><i>That is the answer to "why does it not stop me":</i> training on incomplete recovery is not a violation, it is the condition of improvement. A timer that permitted only 100% freshness would be forbidding the training process itself. Which is why the bands are written as verbs — rest, easy, hard — and not as yes and no.</p>
  <p><b>What follows for your week.</b> The number answers "what quality of work belongs today", not "train or not". A low reading is not a reason to lie down; it is a reason to make today easy and move the quality session. A high reading on Wednesday does not mean the hard session has to be on Wednesday: you have a plan, and the timer is one voice in it.</p>

  <h2 id="three">Three different recoveries in one ecosystem</h2>
  <p>Inside the same app the word recovery names three unrelated things. The confusion is expensive, because people go looking for an answer on the wrong screen.</p>
  <div class="scroll">
  <table>
    <tr><th>What it is</th><th>What it measures</th><th>Where to look</th></tr>
    <tr>
      <td><b>Recovery timer / percentage</b></td>
      <td>Training balance: Base Fitness, Training Load, remaining energy</td>
      <td>The recovery widget on the watch, the card in the app</td>
    </tr>
    <tr>
      <td><b>Heart Rate Recovery</b><br>how fast your pulse drops</td>
      <td>How quickly heart rate decreases after exercise. COROS records it automatically for 2 minutes after a session ends, with the window starting from the final time you pause; in structured run workouts, also during each rest phase</td>
      <td>Activity summary in the app as a graph; in structured workouts, a column in the lap details; and live on the watch while an activity is paused</td>
    </tr>
    <tr>
      <td><b>The recovery zone</b><br>zone one, the recovery run</td>
      <td>Nothing — it is an intensity band, not a measurement</td>
      <td>Heart rate and pace zones</td>
    </tr>
  </table>
  </div>
  <p>Hence a simple reading rule. "How fast does my heart settle" is Heart Rate Recovery, and it says nothing about how many load points you are carrying. "What should I do today" is the timer. "How slowly should I run tomorrow" is zones.</p>

  <h2 id="coach">What FIZKULT.AI computes instead</h2>
  <p>Straight answer, checked against product code rather than memory.</p>
  <p><b>There is no COROS connection today and we are not naming a date.</b> The code lists the doors the product opens: Garmin, Zwift, Google Health and Apple Health to everyone; Wahoo, Peloton, Hammerhead, Polar and WHOOP behind a named allow list. COROS is in neither, so no recovery percentage, no timer and no Base Fitness arrive from a COROS watch — there is nowhere for them to arrive from. What exists instead is an honest question at onboarding: the bot asks what you record your training with, and one answer opens a list that names COROS among six others. Name it and the bot replies that these cannot be connected today and that it has made a note of who is waiting — then offers to connect a Garmin if you happen to have one too. Your answer is written to the event log and goes no further, because there is no door behind it, and the product does not pretend otherwise.</p>
  <p><b>What we do compute is one readiness number from 0 to 100, and it is built out of precisely what the COROS timer leaves out.</b> Five parts with published weights:</p>
  <div class="box">
    <p class="lbl">How readiness is assembled</p>
    <p class="mono">heart rate variability 0.30 · load balance 0.20 · stress 0.20 · resting heart rate 0.15 · sleep duration 0.15</p>
    <p class="note">Each part is scaled so that the middle means "the same as usual for you": the deviation is measured against your own baseline, not against an age table. There is one exception and it is stated out loud — load balance has an absolute meaning by construction, so it is not compared with a personal baseline. With fewer than two parts present there is no number and no line: a composite of one part is not a composite, it is that one part wearing a borrowed name.</p>
  </div>
  <p>The comparison is not better or worse, it is about different things. The COROS timer is assembled from training load and excludes sleep, HRV and stress. Our readiness is assembled mostly from overnight values, and training load enters it as one part of five — that same load balance, weight 0.20. Two different answers to a similar-sounding question, and neither should be substituted for the other in either direction.</p>
  <p><b>And where COROS says "remaining energy" without a mechanism, we name the part that is pulling the number down.</b> The breakdown prints, in English, three lines that a single percentage cannot carry:</p>
  <div class="box">
    <p class="lbl">Three lines from the recovery breakdown</p>
    <p class="mono">The main reason: sleep duration.<br>Missing: stress — those values aren't in today's number, and their weight went to the rest.<br>Part of the load in this number is an estimate, not an instrument reading: 40% of the points.</p>
    <p class="note">Product wording; the example values are made up. The first line appears only on days with a pronounced cause and names one part, chosen by weighted contribution to the total. The second is printed whenever a part is absent, because a number built from four values and a number built from five are not the same number. The third marks how much of the load figure came from estimation rather than measurement.</p>
  </div>
  <p><b>Where the number opens to you, and on which plan.</b> It is printed in the morning message in the recovery block, as a score out of 100 with a word saying whether it is above or below your usual, and it opens up behind a "More on recovery" button. You can reopen that morning at any hour with the "Today" screen. The morning message itself arrives on all three paid levels — but on Light it carries the score without the word, and the topic buttons are not drawn at all, because the word, the colour marks and the personal baseline are judgements and Light does not buy them. On the trial week, Basic and Pro they are all there.</p>
  <p><b>Instead of a countdown, a message that starts a conversation.</b> When a night comes in badly off your own baseline, the product writes first, under the heading <span class="mono">✅ Coach noticed</span>: it names what it saw and asks you a question about it. There are five occasions and they are checked in a fixed order — a sleep score marked red against your usual, then, on a morning whose readiness was in the red, a short night, a drop in overnight HRV or a risen resting heart rate, and failing those, the red readiness itself. One observation per day, and the message carries three buttons: <span class="mono">🙂 All right</span>, <span class="mono">😔 Rough</span> and <span class="mono">🔕 No thanks</span>. A fourth button, the one that opens the observation into a conversation, is drawn only where coach chat is open — and inside that conversation, if a session is planned for today, the coach's reply ends with an offer to take the lighter option.</p>
  <p><b>Its gates, named.</b> Never during quiet hours, which run from 22:00 to 05:30 local time. Not twice in a day — the cooldown on this occasion is 22 hours. Not before the night's data has actually arrived. And inside the plan's allowance for a cheap touch: three a day and seven across a rolling week on the trial week and Pro, one a day and three a week on Basic, and none at all on Light, which is outside the mechanism entirely.</p>
  <p>The difference in one line. A timer answers "how many hours left". Our number answers "how far is this morning from your usual morning" — and then a coach says in words what to do with that today.</p>
""",
  "faq": [
    ("What exactly goes into the COROS recovery calculation?",
     "Three things, named by COROS: Base Fitness, Training Load, and remaining energy since your last exercise. Nothing else is in the number."),
    ("Why does my watch say Fresh after a sleepless night?",
     "Because sleep is not an input. COROS writes this itself: sleep, HRV, daily stress and muscular fatigue, as distinct from cardiovascular fatigue, are currently not part of the recovery calculation, which is why it is important to listen to your body if you feel more or less fatigued than the widget suggests. COROS does measure those things; they live in separate metrics."),
    ("Why do COROS pages give different recovery bands?",
     "Because two families of articles are live at once, and which one applies to you depends on your watch. The eleven EvoLab articles, covering VERTIX, VERTIX 2, APEX, APEX Pro, APEX 2, APEX 2 Pro, PACE 2, PACE 3, PACE Pro, NOMAD and DURA, give 0 to 29 per cent please rest, 30 to 89 ready for easy training, 90 to 100 ready for hard training. The seven Fitness Metrics articles, covering PACE 4, PACE 4 Pro, APEX 4, VERTIX 4, VERTIX 2S and the two KIPRUN models, give 0 to 19 exhausted, 20 to 69 fatigued, 70 to 89 normal, 90 to 100 fresh. The Progress Page article gives a third set of names with no percentages. The top boundary agrees in all of them: 90 per cent is where hard training starts."),
    ("Where does the 96 hours come from, and why does my watch not show a countdown?",
     "The ceiling is stated in the EvoLab articles: the countdown is designed to be used during a training block, with a maximum recovery time set to 96 hours, or four days. Those articles belong to the older model line. The articles written for the newer models never mention a countdown or a ceiling at all — so if your watch is a PACE 4, APEX 4 or VERTIX 4, the documentation gives you a percentage and no timer."),
    ("Nothing resets when the countdown finishes?",
     "Nothing resets; the percentage climbs back. COROS describes it as decreasing when load accumulates in a short period and gradually increasing back towards 100 per cent when no new load arrives. Load Impact over seven days, Base Fitness over 42 days and your weekly load total are unaffected — they keep their own windows."),
    ("Why do the last percentage points come back so slowly?",
     "That is the shape of the curve as COROS describes it: if the percentage is already close to zero it increases rapidly at first, and the rate slows as it approaches 100. The feeling of being basically recovered while the number sits still is the curve, not a fault."),
    ("Can I train if recovery is not 100 per cent?",
     "Yes, and that is the design. COROS writes that you typically do not need to be fully recovered before the next session and suggests scheduling training according to different recovery recommendations. The EvoLab description puts it harder still: to get the best improvement you will have to train with fatigue, but training when you are too tired can easily lead to injury."),
    ("My recovery is always low even though I feel fine. Is it broken?",
     "More likely your zones are. COROS covers this case: if recovery consistently suggests Exhausted, or consistently suggests Normal or Fresh, you may need to adjust your heart rate zones — enter your known threshold heart rate in the app, or take a Running Fitness Test so the zones recalibrate. Recovery is computed from load and load is computed from zones, so wrong zones break both at once."),
    ("How is the recovery timer different from Heart Rate Recovery?",
     "They are unrelated things with similar names. Heart Rate Recovery is how fast your heart rate falls after work: COROS records it automatically for two minutes after a session ends, with the window starting from the final time you paused, and in structured run workouts during each rest phase as well. The recovery timer is about accumulated training balance and has nothing to say about how fast your pulse settles."),
    ("Will my COROS recovery number reach FIZKULT.AI?",
     "No. The product code lists the doors it opens: Garmin, Zwift, Google Health and Apple Health to everyone, and Wahoo, Peloton, Hammerhead, Polar and WHOOP behind a named allow list. COROS is in neither. The manufacturer's figures do not arrive by the side routes either: they are not in an exported workout FIT file, and the six data types COROS syncs to Apple Health do not include recovery or load."),
    ("What does FIZKULT.AI show instead of a timer?",
     "One readiness score from 0 to 100 with published weights: heart rate variability 0.30, load balance 0.20, stress 0.20, resting heart rate 0.15, sleep duration 0.15. Every part is measured as a deviation from your own baseline rather than against an age table. The score arrives in the morning message with a word saying whether it is above or below your usual, and the breakdown behind the button names the single part pulling it down, says which parts were missing today, and says how much of the load figure was estimated rather than measured."),
    ("What of this do I see on my plan?",
     "The first seven days are full Pro, with no card. After that Light is 299 roubles, Basic 499 and Pro 999 for 30 days. The morning message with the readiness score arrives on all three, but on Light it comes without the level word and without the topic buttons. The Coach noticed message about a night off your baseline is an ordinary cheap touch: never in quiet hours, which run from 22:00 to 05:30 local time, a cooldown of 22 hours so not twice in a day, and inside the plan's allowance — three a day and seven a week on the trial week and Pro, one a day and three a week on Basic, none at all on Light. The button that turns the observation into a conversation, and the offer of a lighter session inside it, need coach chat, which is Basic, Pro and the trial week."),
  ],
  "sources": 'Everything said here about COROS comes from COROS documents we opened ourselves on 29 December 2026, each named with its article number and the last-updated date returned in the same response. <b>How it was checked.</b> Pages on <span class="mono">support.coros.com</span> refuse both browsers and fetchers — a real article address and an invented one both answer 403, so the status code there proves nothing. The texts were read through the Zendesk Help Center API on the same domain, <span class="mono">support.coros.com/api/v2/help_center/en-us/articles/&lt;id&gt;.json</span>, which answers 404 to an invented article number and returns title, address, update date and body for a real one — that pair is the control shot. <b>The count of two families is ours and reproducible:</b> we pulled the complete English catalogue through the same API, 680 articles over seven pages, together with the section list that maps each article to a watch model, and then compared the recovery passage in every article that carries one. Eleven articles titled "EvoLab" carry the 0–29 / 30–89 / 90–100 scale and the 96-hour ceiling, and they belong to the sections COROS DURA (26485283220884), COROS APEX (10513055540500), COROS NOMAD (38180411247892), COROS PACE Pro (31426360880148), COROS APEX 2 (10515632017044), COROS APEX 2 Pro (10515563934356), COROS PACE 2 (10513068869652), COROS PACE 3 (18693067484180), COROS APEX Pro (10513053911444), COROS VERTIX (4412789816724) and COROS VERTIX 2 (4410520934676). Seven articles titled "Fitness Metrics" carry the 0–19 / 20–69 / 70–89 / 90–100 scale and contain no countdown and no ceiling: KIPRUN GPS 900 (13759819733140), KIPRUN GPS 500 (4412802807444), COROS VERTIX 4 (56041411634324), COROS PACE 4 (42974617577620), COROS VERTIX 2S (25082295795604), COROS APEX 4 (41966403972500) and COROS PACE 4 Pro (53639656438548); the general article "COROS Fitness Metrics Explained" (360061452651, 29 Dec 2026) belongs to the same family. Other articles used: "Understanding the Recovery Widget" (15406707571732, 8 Dec 2026, in the Troubleshoot section) — the three inputs, the quoted exclusion of sleep, HRV, daily stress and muscular fatigue, the behaviour of the percentage under accumulating load, the slowing return near 100%, and the always-low or always-high case with its advice about zones; "EvoLab" (10513068869652 and its ten siblings) — the Recovery Timer and Suggestion section with the 96-hour ceiling, the 100-mile race caveat, the three-band scale and the sentence about training with fatigue; "Progress Page" (15284442160532, 23 Nov 2026) — the Fresh, Rested, Fatigued, Exhausted set with suggested session types; "Heart Rate Recovery" (49993205300628, 29 Dec 2026) — the two-minute window starting from the final pause, the rest phases of structured run workouts, and where to view the result; "Overnight HRV" (20959044334612, 27 Dec 2026) — automatic nightly measurement in ten-minute intervals, five nights to establish a Normal Range, and the model list; "Understand Your COROS Sleep Score" (51716381180948, 20 Dec 2026) — the six factors, the 0–59 / 60–79 / 80–100 bands and its own model list; "Running Fitness Test" (36183438217364, 27 Dec 2026) — the link between zones and load; "Connecting Apple Health with COROS App" (360041549551, 26 Dec 2026) — the six data types. <b>Our own conclusions are marked as ours in the text:</b> that the surviving common rule across the two scales is the one to use, that the last percentage points cost more than the first, that the ceiling is an honest boundary a four-day timer cannot cross, and that the usual error is reading only the timer. <b>What COROS does not publish, and is therefore absent here:</b> the recovery formula, what "remaining energy" is in measurable terms, how many hours any given percentage is worth, and which of the two published scales supersedes the other. <b>Everything said about FIZKULT.AI was checked against product code on 29 December 2026</b>, on branch origin/main at commit <span class="mono">c9b03487c</span>: the open and gated connection lists and the absence of COROS from both; the onboarding list of watches we cannot read, the reply the bot gives and the recording of that answer in the event log with no linking job behind it; the five readiness parts and their weights; the scaling against a personal baseline and the stated exception for load balance; the rule that fewer than two parts means no number and no line; the printing of the score in the morning message, the "More on recovery" button and the "Today" screen; the three breakdown lines quoted above in their English wording; the tier table that withholds judgements on Light and the keyboard that therefore draws no topic buttons there; the "Coach noticed" message with its five occasions in their checked order, its three buttons, its 22-hour cooldown, and the conversation button drawn only with coach chat; the lighter-session offer appended to a coach-chat reply when a session is planned (its wording is marked draft in the product, so it is described here, not quoted); the quiet-hours window running from 22:00 to 05:30 local time; and the per-plan touch allowances of three a day and seven a week on Pro and the trial week, one a day and three a week on Basic, with the cheapest plan outside the feature entirely. Prices and plan contents follow our own <a href="/en/pricing">pricing page</a> on the same date. <span class="note">FIZKULT.AI is an independent service. COROS, Garmin, Zwift, Apple and Google are marks of their owners; we are not affiliated with them and not endorsed by them.</span>',
  "cta_h2": "Let recovery be explained in words, not in a countdown",
  "cta_body": '<p>Seven days of full Pro, no card. Every morning one readiness score out of 100 — built from your variability, resting heart rate, stress, sleep and load balance, and measured against your own baseline rather than an age table. Behind the button it names the one part pulling the number down, and which parts were missing today. When a night comes in badly off your usual, the coach writes first — names what it saw and asks you about it — and on the plans with coach chat that message opens into a conversation. COROS cannot be connected today and we are not naming a date, but the bot asks what you record your training with: name the brand and the answer is kept.</p>',
  "start": "site_en_coros_recovery_timer",
  "back_extra": ' &middot; <a href="/en/coros-evolab">COROS EvoLab</a> &middot; <a href="/en/coros-marathon-level">COROS Marathon Level</a> &middot; <a href="/en/coros-running-fitness-vo2max">COROS Running Fitness and VO2 Max</a> &middot; <a href="/en/coros-training-status">COROS Training Status</a> · <a href="/en/garmin/recovery-time">Garmin Recovery Time</a> · <a href="/en/garmin/hrv-status">Garmin HRV Status</a> · <a href="/en/garmin/recovery-heart-rate">Recovery heart rate</a>',
}
