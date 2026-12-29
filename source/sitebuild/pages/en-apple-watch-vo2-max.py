PAGE = {
  "slug": "apple-watch-vo2-max",
  "lang": "en",
  "alt": "apple-watch-cardio-fitness",
  "date": "2026-12-29",
  "modified": "2026-12-29",
  "title": "Apple Watch VO2 max: can Cardio Fitness show you got fitter?",
  "desc": "What Apple measures to produce a Cardio Fitness number, the four conditions that decide whether you get one, the 14-65 range, the low cardio fitness notification, and the one comparison that matters: Apple's own noise figures against the size of a real training gain.",
  "ogdesc": "Apple publishes its own error bars for Cardio Fitness. Put them next to the size of a real training gain and the honest reading horizon becomes a season, not a month.",
  "kicker": "FIZKULT.AI / Apple Watch",
  "h1": "Apple Watch VO2 max: can Cardio Fitness show you got fitter?",
  "lead": "Cardio Fitness is the one Apple Watch number with a scale the outside world recognises. A VO2 max of 52 means something to a coach, a cardiologist and a race forum in a way that a readiness score never will. Apple publishes a technical paper with its own error bars, and in the same paper it says how much VO2 max actually moves with training. Put those two figures side by side and you get the only question worth asking about your chart: is the line you are staring at a training effect, or the instrument breathing? Everything below is quoted from Apple's support article and its white paper, with the arithmetic done in the open.",
  "about": ["Apple Watch Cardio Fitness", "VO2 max estimate from a wrist device", "Cardio fitness notification threshold"],
  "router": [
    ("#short", "The short answer", "what the number is and how far you can trust its movement"),
    ("#words", "Measurement or estimate", "Apple says both, in two different documents"),
    ("#conditions", "Why your number is stuck", "the four conditions and two cold-start rules"),
    ("#counts", "What counts and what never will", "three outdoor workout types, and the triathlete problem"),
    ("#noise", "Signal against noise", "Apple's error bars next to the size of a real gain"),
    ("#notification", "The low cardio fitness notification", "the only threshold Apple states as a number"),
    ("#steptest", "The Step Test", "six minutes on the spot, and why it is a separate series"),
    ("#fizkult", "What reaches FIZKULT.AI", "the door, the sanity frame and how we print the number"),
  ],
  "body": """  <h2 id="short">The short answer</h2>
  <div class="answer">
    <p><b>Cardio Fitness is a modelled VO2 max, built from how your heart rate answers your pace.</b> Apple's white paper puts it plainly: the number is made &ldquo;by measuring a user's heart rate response to physical activity&rdquo;. There is no VO2 sensor on a wrist, and Apple does not claim one.</p>
    <p><b>Only three workout types feed it: Outdoor Walk, Outdoor Run and Hiking</b>, plus passive estimates while you simply walk outdoors. Indoor work is excluded in so many words. Four conditions decide whether a session produces a number: relatively flat ground, adequate GPS, adequate heart rate signal quality, and roughly a 30 percent rise through the range from resting to maximum heart rate.</p>
    <p><b>The supported range is 14 to 65 ml/kg/min</b>, and classification into levels is for users 18 and over with no active pregnancy logged in Health.</p>
    <p><b>The figure to hold on to is Apple's own consistency number.</b> Within one person, repeated estimates have a median standard deviation of 1.3 ml/kg/min, and 2.9 at the 90th percentile. That is the width of the noise in your chart.</p>
    <p><b>And here is the comparison nobody makes.</b> Apple's own introduction says six to twelve weeks of hard training typically moves VO2 max by about 5 to 10 percent &mdash; for a 50 ml/kg/min athlete, 2.5 to 5 units against noise of 1.3 to 2.9. The signal clears the noise, but only just, and only on the timescale of a training block. A week-to-week wobble of one unit is the instrument, not you.</p>
  </div>

  <h2 id="words">Measurement or estimate: Apple says both</h2>
  <p>The label on a quantity is already a claim, and here Apple has published two of them.</p>
  <div class="box">
    <p class="lbl">Apple Support, &ldquo;Track your cardio fitness levels&rdquo;</p>
    <p>&ldquo;Cardio fitness is a measurement of your VO2 max, which is the maximum amount of oxygen your body can consume during exercise. Your cardio fitness level is a strong indicator of your overall physical health and a predictor of your long-term health.&rdquo;</p>
  </div>
  <div class="box">
    <p class="lbl">Apple white paper, &ldquo;Using Apple Watch and iPhone to estimate Cardio Fitness with VO2 max&rdquo;</p>
    <p>&ldquo;Cardio fitness on Apple Watch or iPhone is an estimation of a user's VO2 max, in ml/kg/min, which is made by measuring a user's heart rate response to physical activity.&rdquo;</p>
  </div>
  <p><b>Those are different classes of claim.</b> A measurement is what happens in a lab: the same paper describes cardiopulmonary exercise testing as riding or walking at rising intensity in a face mask, which &ldquo;allows for the direct measurement of oxygen in inhaled and exhaled air&rdquo;. An estimation is a model standing on observable things &mdash; heart rate against pace &mdash; and inferring where your ceiling would be if you had gone there. The watch does the second. Hold on to the engineering document's wording; it is the one that tells you how to read the chart.</p>
  <p><b>What the model needs besides heart rate.</b> The support article lists age, sex, weight, height and <b>medications that might affect your heart rate</b>. That last item is not a formality. The estimate is built from submaximal projections, so &ldquo;users don't need to achieve peak heart rate to receive an estimate; however, a notion of peak heart rate is needed&rdquo;. If beta blockers hold your peak down, that notion is wrong unless you flag the medication in Health Details. Apple states the failure mode from the other side too: &ldquo;Certain conditions or medications that limit your heart rate might cause an overestimation of your VO2 max.&rdquo;</p>
  <p><b>And one property of the quantity itself, which is nobody's fault.</b> VO2 max is normalised to body mass. Lose three kilograms and the number rises whether or not a single aerobic adaptation occurred. Read a post-weight-loss jump as arithmetic first, fitness second.</p>

  <h2 id="conditions">Why your number is stuck</h2>
  <p>This is the practical section. It explains why one runner's Cardio Fitness refreshes weekly and another's has not moved since spring.</p>
  <p>The white paper states the conditions in a single sentence. A value <b>may</b> be generated after walking, running or hiking outdoors:</p>
  <ul>
    <li><b>on relatively flat ground;</b></li>
    <li><b>with adequate GPS;</b></li>
    <li><b>with adequate heart rate signal quality;</b></li>
    <li><b>with adequate exertion</b> &mdash; an &ldquo;approximate increase of 30 percent of the range from resting heart rate to max&rdquo;.</li>
  </ul>
  <p>Two cold-start rules sit in the same paragraph: <b>your first such workout will not generate an estimate</b>, and you need to have worn the watch for one day before a first estimate is possible. The support article says the same thing from the user's side: at least 24 hours of wear, then several qualifying workouts and passive measurements.</p>
  <p><b>Four practical consequences.</b></p>
  <p><b>Hills break it.</b> &ldquo;Relatively flat ground&rdquo; is a statement about the model, not about your legs: on a climb the relationship between heart rate and pace changes, and the translation the model depends on stops holding. If every run you own is a trail run, a sparse chart is correct behaviour, not a fault.</p>
  <p><b>An easy walk is not enough.</b> Thirty percent of heart rate reserve is a real effort. Walking the dog usually does not clear it, which is why constant wearers often still see nothing.</p>
  <p><b>Signal quality is mostly strap tension.</b> A watch sliding on the wrist leaves gaps in the heart rate series and the estimate does not form. This is the one condition on the list that is free to fix.</p>
  <p><b>You do not have to start a workout at all.</b> Apple measured the two routes against each other: in the design group, non-workout estimates averaged 0.32 ml/kg/min higher than workout estimates, and in validation no significant difference was detected. Passive is not second class.</p>
  <p><b>And your history can be rewritten.</b> If Health detects your previous estimates could be more accurate, you are offered the chance to update your data, and a notification then shows how they changed. The chart is not an archive; it is a current best reading of the past.</p>

  <h2 id="counts">What counts, and what never will</h2>
  <div class="scroll">
  <table>
    <tr><th>Activity</th><th>Feeds the estimate</th><th>Apple's words</th></tr>
    <tr><td><b>Outdoor Walk</b></td><td>Yes</td><td>Named in the list.</td></tr>
    <tr><td><b>Outdoor Run</b></td><td>Yes</td><td>Named in the list.</td></tr>
    <tr><td><b>Hiking</b></td><td>Yes</td><td>Named in the list.</td></tr>
    <tr><td><b>Outdoor walking with no workout started</b></td><td>Yes</td><td>Passive measurements are named in both documents.</td></tr>
    <tr><td><b>Anything indoors</b></td><td>No</td><td>&ldquo;Indoor workouts, including ones that require gym equipment, do not count towards your cardio fitness estimate.&rdquo;</td></tr>
    <tr><td><b>Push workouts</b> (wheelchair)</td><td>No</td><td>Footnote to the support article: &ldquo;Push workouts are not supported.&rdquo;</td></tr>
    <tr><td><b>Cycling, swimming, everything else</b></td><td>Not named by Apple</td><td>The list is closed and consists of three outdoor pedestrian types. We will not put words in Apple's mouth about the bike, but it is not on the list.</td></tr>
  </table>
  </div>
  <p><b>For a triathlete this is blunt: the metric lives on your run volume only.</b> A week of two long rides and three swims produces no estimate at all, while a lighter week of three jogs produces several. That does not make the number bad &mdash; it makes it a running metric wearing a general-fitness label. For the bike side the honest handle is threshold power, not this.</p>
  <p><b>For a road runner it is good news.</b> Any ordinary outdoor run on ground that is not too steep already qualifies. Expect a winter flatline if you move to a treadmill: the chart will not fall, it will stop, and the drop people report in spring is usually the first fresh estimate after months of nothing.</p>
  <p class="note">Availability is high but not total: in Apple's validation, 90 percent of outdoor pedestrian workouts longer than 5.75 minutes produced an estimate. One skipped run is normal. A silent month means one of the four conditions is failing.</p>

  <h2 id="noise">Signal against noise: the comparison that decides everything</h2>
  <p>Apple is unusual among watch makers in publishing a table instead of an adjective. In its study, participants completed cardiopulmonary exercise tests on a treadmill or cycle ergometer wearing Series 4 or later; the reference value was a linear projection from the submaximal portion of the test to the age-predicted maximum heart rate, lowered for anyone on heart-rate-limiting medication.</p>
  <div class="scroll">
  <table>
    <tr><th>What was measured</th><th>watchOS 11</th><th>watchOS 26</th></tr>
    <tr><td><b>Validity</b> &mdash; error against the lab reference, ml/kg/min, mean +/- SD (design / validation)</td><td>1.2 +/- 4.4 / 1.4 +/- 4.7</td><td>0.2 +/- 5.0 / 0.4 +/- 5.6</td></tr>
    <tr><td><b>Reliability</b> &mdash; ICC against an estimate made more than 28 days earlier</td><td>0.89 / 0.86</td><td>0.95 / 0.93</td></tr>
    <tr><td><b>Consistency</b> &mdash; within-person SD of estimates, median</td><td>1.2 (3.7 %) / 1.2 (3.4 %)</td><td>1.3 (4.1 %) / 1.3 (3.9 %)</td></tr>
    <tr><td>The same, 90th percentile</td><td>2.6 (7.6 %) / 2.6 (7.2 %)</td><td>2.9 (8.7 %) / 2.9 (7.8 %)</td></tr>
    <tr><td><b>Availability</b> &mdash; share of outdoor pedestrian workouts over 5.75 min yielding an estimate</td><td>79 % / 78 %</td><td>90 % / 90 %</td></tr>
    <tr><td>Share of people getting at least one estimate in their first ten such workouts</td><td>93 % / 93 %</td><td>98 % / 97 %</td></tr>
  </table>
  </div>
  <p class="note">Design group N = 534 (540 on watchOS 26), validation N = 221. Mean age 53 +/- 18 years, reference VO2 max 31.7 +/- 10.6 ml/kg/min, roughly a tenth with known coronary artery disease. Apple states that racial and ethnic diversity in the study population did not approximate the U.S. population, and argues the key input &mdash; heart rate &mdash; has been shown accurate across skin tones.</p>
  <p><b>Now the reading, and this part is ours rather than Apple's.</b></p>
  <p><b>Bias is nearly gone; spread is not.</b> A mean error of 0.2 to 0.4 units says the algorithm does not systematically lean one way across a group. A standard deviation around 5 says your personal number may sit five units from what a lab would say. For comparing yourself against a published age table that is a lot. For watching your own line it matters far less, because a constant offset moves your whole chart together and cancels out of every comparison you actually make.</p>
  <p><b>Within one person the instrument is roughly four times tighter than it is against a lab.</b> Median within-person spread is 1.3 units, about four percent. That is the honest noise floor of your chart. Our working rule: <b>treat anything under two units as weather.</b> For one person in ten the noise reaches three.</p>
  <p><b>Now put that next to a real gain.</b> Apple's own introduction says that over programmes of six to twelve weeks, VO2 max improvements were generally about 5 to 10 percent. For a 50 ml/kg/min runner a successful block buys 2.5 to 5 units against noise of 1.3 to 2.9. <b>A hard-won training block clears the instrument by a factor of roughly two.</b> Enough to see &mdash; and nowhere near enough to see in four weeks, or in any single estimate.</p>
  <p><b>The asymmetry is the useful part.</b> The same paragraph notes that declines with inactivity &ldquo;have been reported to be of similar or greater magnitude (up to a 27 percent decline) over far shorter time periods (2 to 3 weeks)&rdquo;. So the chart is a weak instrument for proving you gained and a decent one for showing you lost: a three-unit drop after two weeks off is probably real, a three-unit rise over the same fortnight probably is not.</p>
  <p><b>A system update can move your line on its own.</b> On watchOS 11 the mean error ran 1.2 to 1.4 units high; on watchOS 26 it is 0.2 to 0.4. Updating could therefore shift your numbers down by around a unit. If your chart has a clean step in an update month, look there before you look at your legs.</p>
  <p><b>Why any of it is worth caring about.</b> Apple cites Laukkanen and colleagues: in a study of over 500 men followed for 11 years, each 1 ml/kg/min increase in VO2 max was associated with a 9 percent lower risk of death. That is a population association, not a promise to you &mdash; but it explains why Apple pushed this metric down into low fitness ranges rather than up into elite ones, and why the only threshold it publishes is a health threshold.</p>

  <h2 id="notification">The low cardio fitness notification</h2>
  <p>The level names and their boundaries are not printed on Apple's support page. They depend on your age and sex and are shown in the app under &ldquo;Show All Cardio Fitness Levels&rdquo;. We are not going to invent a table Apple did not publish.</p>
  <p>One threshold Apple does state as a number, and it is the notification:</p>
  <ul>
    <li>the feature arrived in iOS 14.3, then offered from age 20;</li>
    <li>as updated in iOS 26.2, <b>the threshold is the lowest quintile for sex and age</b> &mdash; the bottom fifth of the distribution &mdash; for users aged 18 and above;</li>
    <li>the distribution comes from the Apple Heart and Movement Study;</li>
    <li>it is <b>opt-in</b>: you complete an onboarding flow in Health that collects age, sex and relevant medication, and explains what can lower cardio fitness.</li>
  </ul>
  <p>The support article describes the behaviour: if your levels are low for your age and sex you get a notification, and if they stay low you get further ones.</p>
  <p><b>How an endurance athlete should read this: as nothing.</b> The bottom quintile of the general population is a public-health line, not a performance line. Anyone training four times a week will never cross it, so the absence of a notification carries no information about your form at all. The metric earns its keep in a different role &mdash; a slow line across a season &mdash; and the previous section is where that is read.</p>
  <p class="note">A low reading is not a diagnosis, and this page will not pretend otherwise. If the number is persistently low and that matches how you actually feel, the sensible next step is a conversation with a doctor, not a rebuilt training plan.</p>

  <h2 id="steptest">The Step Test: six minutes instead of a run</h2>
  <p>The newest branch of the same metric is an on-demand test that needs no road. The white paper describes it: a value can be generated on all iPhone 16 models and later, plus iPhone 15 Pro and 15 Pro Max, with a heart rate source &mdash; Apple Watch, AirPods Pro 3 or a third-party chest strap. It is a <b>six-minute guided assessment</b> that asks you to step in place at gradually increasing cadences, with your pose tracked by the iPhone camera. The support article adds the requirements: an iPhone with Apple Intelligence and iOS 27.3 or later, and a watch on watchOS 27.2 or later with Heart Rate data enabled, AirPods Pro 3, Power Beats Pro or a third-party monitor. The path is Health, Longevity tab, Show All next to Remaining Assessments, Test Your VO2 Max.</p>
  <p><b>Apple's own caveat sits right there:</b> &ldquo;Your cardio fitness levels from a Step Test may differ from the levels you receive from your workouts or passive measurements.&rdquo; The white paper measures the difference. Mean absolute difference between a person's Step Test estimate and their watch estimate within 30 days: 2.2 +/- 1.8 ml/kg/min in design, 2.5 +/- 2.0 in validation, medians 1.8 and 2.1. The Step Test's own validity against the lab is 1.7 +/- 5.1 and 1.5 +/- 5.8, with test-retest ICC of 0.92 and 0.90.</p>
  <p><b>So treat them as two series, not one chart.</b> A two-unit systematic difference is exactly the size of the thing you were hoping to detect. Pick one method and follow it. This is the same discipline that applies when you change watch brands, for the same reason: a change of instrument looks identical to a change in you.</p>

  <h2 id="fizkult">What reaches FIZKULT.AI, and how we print it</h2>
  <p>We are a Telegram coach for endurance athletes, not an Apple product, and everything here is checkable in our source.</p>
  <p><b>The door is open to everyone.</b> Apple Health sits in our list of open connections on the &ldquo;Watches and data&rdquo; screen, alongside Zwift and Google Health: no allowlist, no tier, no application form. The bot issues a one-time code <b>in a private chat only</b> &mdash; a check in the handler, not a convention. It lives one hour and goes into the Junction Vital Connect app on your iPhone, where you grant the Health permissions. The phone is a required link: the watch writes to Health, the app carries it out.</p>
  <p><b>Apple's branded verdicts do not reach us. Measurements do.</b> There is no &ldquo;outside your typical range&rdquo; flag, no 0-10 readiness score, no sleep score, no 1-10 effort rating and no training load label in the feed &mdash; those are computed and shown inside Apple's own apps. Our intake reads quantities:</p>
  <div class="scroll">
  <table>
    <tr><th>What we accept</th><th>What the coach does with it</th></tr>
    <tr><td><b>Workout:</b> sport, start and end, moving time, distance, average and max heart rate, calories, elevation gain, average speed, average and weighted power; time-in-heart-rate-zone buckets when the source sends them</td><td>weekly volume, the price of a session in load points, plan against actual</td></tr>
    <tr><td><b>Sleep</b> with stages, and <b>daily totals:</b> steps, distance, active and basal calories, floors</td><td>last night against your own baseline, and the background of the day</td></tr>
    <tr><td><b>Heart rate</b> / <b>HRV</b> / <b>respiratory rate</b> / <b>blood oxygen</b> / <b>stress</b></td><td>resting heart rate, the make-up of morning readiness, the &ldquo;More on recovery&rdquo; screen</td></tr>
    <tr><td><b>VO2 max estimate</b></td><td>its own line in the recovery screen, with an estimate mark and the date it was measured</td></tr>
    <tr><td><b>Weight</b> and body composition / <b>profile</b></td><td>last known value, dated</td></tr>
  </table>
  </div>
  <p><b>The VO2 max estimate is the one Apple-branded figure that can travel</b>, because it lives in Health as a quantity of its own and our intake accepts quantities of that kind. Whether it arrives from <i>your</i> phone depends on what your devices produce and on the per-type permissions you grant: in Health, access is granted type by type, and a switch left off looks to the receiving app like emptiness, not like an error. One way to find out &mdash; connect, then open &ldquo;More on recovery&rdquo; under the morning message.</p>
  <p><b>The gates, in the order the number passes through them.</b></p>
  <ul>
    <li><b>The sanity frame is 20 to 90 ml/kg/min.</b> A value outside it is not written to the column; it goes to the journal as an event. Since Apple's supported range starts at 14, a value from the bottom of Apple's scale will not clear our frame. The frame stops instrument garbage rather than censoring records, and we name it out loud so a missing line does not read as a loss.</li>
    <li><b>One value per day, the last one &mdash; not an average.</b> VO2 max is a state, not something that oscillates within a day; averaging two estimates from one day would invent a third.</li>
    <li><b>It is kept as last known, with its own measurement date.</b> Up to 180 days it is an ordinary line, the date doing the honest work. Older than that, the same line carries an explicit stale marker rather than vanishing &mdash; disappearing would recreate the failure the rule exists to prevent: the value exists and the person is shown nothing.</li>
    <li><b>An estimate mark follows the number, with one legend at the foot of the block:</b> in English the product prints <span class="mono">* &mdash; estimated by your watch</span>. It is written without a denial &mdash; not &ldquo;this is not a direct reading&rdquo;, just whose arithmetic it is.</li>
    <li><b>Our field registry classes it as an estimate, not a measurement,</b> with the reason written into the code: VO2 max is measured only in a lab by gas exchange, watches compute it with a model, and there is no direct VO2 max sensor on a wrist. It said &ldquo;measurement&rdquo; once; that was corrected on the merits.</li>
    <li><b>Its baseline is a pair, not a mean</b> &mdash; first and last value over a period, because averaging sparse point readings would present one sample as a summary.</li>
  </ul>
  <p><b>Where you see it, and the tier gates.</b> The line lives in the &ldquo;More on recovery&rdquo; screen, opened by a button under the morning message, and in &ldquo;My data&rdquo;. The morning message arrives on every paid level and during the trial week. The judgements inside it &mdash; your baseline next to the number, the colour mark, the worded level and the coach's words &mdash; are not included on Light: that level sells measurements without judgements. On Basic, Pro and the trial week they are there, and the <span class="mono">AI breakdown</span> button is drawn only with that right. Levels and prices are on the <a href="/en/pricing">pricing page</a>.</p>
  <p><b>One structural difference worth knowing.</b> In Apple's design VO2 max is also an input to the per-workout effort rating, from which the weekly training load is assembled, so a stale VO2 max propagates into the label on your week. In ours it is not a term at all: a session's price comes from time spent in heart rate zones. Neither approach is free &mdash; ours inherits the provider's zone boundaries, built on a maximum heart rate we do not know &mdash; but the dependency is different, and knowing which one you are reading is the point.</p>
""",
  "faq": [
    ("Is Apple Watch Cardio Fitness a measurement or an estimate?",
     "Apple uses both words. The support article calls cardio fitness a measurement of your VO2 max; the technical white paper calls it an estimation made by measuring your heart rate response to physical activity. Trust the white paper when reading your chart: a real VO2 max measurement means a face mask and gas exchange during a cardiopulmonary exercise test, and no wrist device does that."),
    ("Which workouts produce a VO2 max estimate?",
     "Outdoor Walk, Outdoor Run and Hiking in the Workout app. Apple states that indoor workouts, including ones that require gym equipment, do not count towards the estimate, and that push workouts are not supported. Cycling and swimming are not named at all. Estimates are also generated passively while you walk outdoors without starting a workout."),
    ("Why has my VO2 max not updated for weeks?",
     "Apple's white paper lists four conditions: relatively flat ground, adequate GPS, adequate heart rate signal quality, and adequate exertion, which it puts at roughly a 30 percent rise through the range from resting to maximum heart rate. Hills, an easy pace and a loose band are the usual culprits. In Apple's validation 90 percent of qualifying outdoor pedestrian workouts over 5.75 minutes produced an estimate, so one skipped run is normal and a silent month is not."),
    ("Do I need to start a workout to get an estimate?",
     "No. Estimates are also collected passively while you walk outdoors. In Apple's design group, non-workout estimates averaged 0.32 ml/kg/min higher than workout estimates, and in validation no significant difference was detected."),
    ("How accurate is the Apple Watch VO2 max estimate?",
     "Apple publishes the figures. For the watchOS 26 algorithm the error against the lab reference is 0.2 plus or minus 5.0 ml/kg/min in the design group and 0.4 plus or minus 5.6 in validation: almost no systematic bias, but an individual reading can sit several units from a lab value. Within one person the estimates are far steadier, with a median spread of 1.3 units and 2.9 at the 90th percentile."),
    ("How much does my number have to move before it means anything?",
     "Our conclusion from Apple's own figures: treat movement under two units as noise, since the within-person median spread is 1.3 and reaches 2.9 for one person in ten. Apple also notes that six to twelve week training programmes typically improve VO2 max by about 5 to 10 percent, so a genuine block of work clears the noise by roughly a factor of two. On a four-week horizon it does not. And VO2 max is normalised to body mass, so weight loss alone raises it."),
    ("Why does the number drop faster than it rises?",
     "Because that is how the physiology behaves, and Apple says so in its own introduction: gains over six to twelve weeks are typically 5 to 10 percent, while declines with inactivity have been reported at similar or greater magnitude, up to 27 percent, over just two to three weeks. So this chart is a weak instrument for proving you gained fitness and a reasonable one for showing you lost it."),
    ("My VO2 max jumped after a software update. What happened?",
     "Most likely the algorithm changed. Apple's table shows a mean error of 1.2 to 1.4 units high on watchOS 11 against 0.2 to 0.4 on watchOS 26, so the update itself could shift your numbers down by around a unit. Look for a clean step in the month you updated before you look at your training."),
    ("What is the low cardio fitness notification and when does it fire?",
     "It fires when your level is low for your age and sex, and keeps firing if it stays low. The white paper gives the threshold: as updated in iOS 26.2 it is the lowest quintile for sex and age for users aged 18 and above, determined from Apple Heart and Movement Study data. It is opt-in, via an onboarding flow in Health that collects age, sex and relevant medication. An endurance athlete will never see it, and its silence says nothing about training."),
    ("How is the iPhone Step Test different from the watch estimate?",
     "It is a six-minute guided test where you step in place at gradually increasing cadences, with pose tracked by the iPhone camera and heart rate recorded by an Apple Watch, AirPods Pro 3, Power Beats Pro or a third-party monitor. It needs an iPhone with Apple Intelligence and iOS 27.3 or later. Apple warns that Step Test levels may differ from workout-derived levels and measures the gap at 2.2 plus or minus 1.8 ml/kg/min, which is the same size as the change you would be hunting. Keep the two as separate series."),
    ("Does the VO2 max estimate reach FIZKULT.AI?",
     "It is the one Apple-branded figure that can, because it lives in Health as a quantity of its own and our intake accepts quantities of that kind. Whether it arrives from your phone depends on what your devices produce and on the per-type permissions you grant in Health. Connect and look at the More on recovery screen under the morning message."),
    ("How does FIZKULT.AI display it?",
     "With an estimate mark straight after the number and one legend at the foot of the block, which in English reads: estimated by your watch. It carries the date it was measured. Up to 180 days old it is an ordinary line; older than that it is marked as stale rather than hidden. Our field registry classes it as an estimate, not a measurement, and our intake frame is 20 to 90 ml/kg/min, so a value from the bottom of Apple's 14 to 65 scale will not pass."),
  ],
  "sources": '<p>Everything stated about Apple comes from Apple\'s own pages, each opened by us on 29 December 2026. <b>The definition of cardio fitness, the qualifying workout types, the exclusion of indoor work and push workouts, the notification behaviour, the 14-65 ml/kg/min range, the age and pregnancy conditions on classification, the inputs to the estimate, the overestimation warning, the 24 hours of wear, the retroactive update of past estimates, and the Step Test requirements and path</b> &mdash; support article <a href="https://support.apple.com/en-us/108790">Track your cardio fitness levels</a>, published date on the page 14 December 2026 (checked 29 December 2026). <b>The estimation wording, the description of cardiopulmonary exercise testing, the four conditions and two cold-start rules, the history of the range, the watchOS 26 algorithm, passive estimates and the 0.32 ml/kg/min figure, the lowest-quintile notification threshold from iOS 26.2 and its basis in the Apple Heart and Movement Study, the six-minute Step Test design, the training and detraining magnitudes, the Laukkanen mortality association, and every number in the validity, reliability, consistency and availability tables</b> &mdash; Apple white paper <a href="https://www.apple.com/health/pdf/Using_Apple_Watch_and_iPhone_to_estimate_Cardio_Fitness_with_VO2_max.pdf">Using Apple Watch and iPhone to estimate Cardio Fitness with VO2 max</a>, December 2026 revision (checked 29 December 2026). Both were read in full, not merely pinged: <span class="mono">support.apple.com</span> answers 200 with a generic page for invented paths, so a status code there proves nothing and each page was confirmed by its body.</p><p>What Apple does not publish, and so is not here: the names and boundaries of the cardio fitness levels, shown in the app by age and sex; the estimation formula; and which models run which version of the algorithm. Conclusions that are ours rather than Apple\'s are marked as such in the text: the two-unit threshold for a readable change, the signal-against-noise comparison, the detraining asymmetry argument, the reading of a step in an update month, the consequence for triathletes and winter treadmill running, and the note on mass normalisation.</p><p>Everything stated about FIZKULT.AI is <b>verified against the product source on 29 December 2026</b>, on branch origin/main at <span class="mono">c9b03487c</span>: Apple Health in the list of open connections, the one-time code issued in private chat only, the accepted resource list and workout summary fields, the VO2 max resource and the last-value-per-day rule, the 20-90 ml/kg/min intake frame, the 180-day staleness threshold and its marker, the estimate mark and its English legend, the field registry class with the reason recorded beside it, the first-and-last baseline form for rare quantities, the recovery and My data screens, the tier room table and the separate judgements table, and the computation of a session\'s price from heart rate zone buckets with no VO2 max term. <span class="note">FIZKULT.AI is an independent service. Apple, Apple Watch, iPhone, AirPods, Vital Connect, Junction and Telegram are marks of their owners; we are not affiliated with them and are not endorsed by them.</span></p>',
  "cta_h2": "Connect Apple Health and let your VO2 max stand next to the rest",
  "cta_kicker": "FIZKULT.AI / Apple Watch",
  "cta_body": '<p>Seven days of full Pro. The bot issues a one-time code in a private chat and it lives for an hour: enter it in Vital Connect on your iPhone and allow access to Health. Your VO2 max estimate, if you have one, appears in the morning recovery screen with an estimate mark and the date it was measured, beside resting heart rate, HRV and sleep. We do not relabel our own arithmetic with somebody else\'s brand name, and we do not pass an estimate off as a measurement.</p>',
  "start": "site_en_apple_watch_vo2_max",
  "back_extra": ' &middot; <a href="/en/apple-watch-training-load">Apple Watch training load</a> &middot; <a href="/en/apple-watch-vitals">Apple Watch Vitals</a> &middot; <a href="/en/garmin/vo2max">VO2 max on Garmin</a> &middot; <a href="/en/garmin/fitness-age">Fitness Age</a> &middot; <a href="/en/pricing">Pricing</a>',
}
