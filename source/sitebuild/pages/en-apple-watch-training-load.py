PAGE = {
  "slug": "apple-watch-training-load",
  "lang": "en",
  "alt": "apple-watch-training-load",
  "date": "2026-12-29",
  "modified": "2026-12-29",
  "title": "Apple Watch training load: a 1-10 rating holding up the whole scheme",
  "desc": "Where the effort rating from 1 to 10 comes from, what Apple puts into it, how editing it by hand differs from the automatic estimate, how seven days are compared with twenty-eight, and what changes when load is counted in heart rate zone points instead.",
  "ogdesc": "Apple's training load rests on one editable number per workout. Ours rests on seconds spent in heart rate zones. Same question, different foundations.",
  "kicker": "FIZKULT.AI / Apple Watch",
  "h1": "Apple Watch training load: a 1-10 rating holding up the whole scheme",
  "lead": "If you have come from TSS, TRIMP or Garmin's load, Apple's version will feel strange, and the strangeness is worth naming precisely. Every other mainstream training load is denominated in something the device measured. Apple's base unit is an effort rating from 1 to 10 that an algorithm guesses and you are invited to overwrite. That is not a flaw &mdash; a rating you can correct is in some ways more honest than a number you cannot argue with &mdash; but it decides everything downstream, including what a week's label actually means. Below: what Apple puts into the rating, the three doors for changing it, exactly how seven days are weighed against twenty-eight, and what the same question looks like when the unit of account is seconds in heart rate zones instead.",
  "about": ["Apple Watch training load", "Workout effort rating 1 to 10", "Acute and chronic training load"],
  "router": [
    ("#short", "The short answer", "three numbers, and the one you can touch"),
    ("#unit", "The unit of account", "what goes into an effort rating"),
    ("#manual", "Rewriting it by hand", "three doors, and the discipline it demands"),
    ("#ratio", "Seven days against twenty-eight", "what is compared and what comes out"),
    ("#read", "Reading the five words", "including the two they cannot distinguish"),
    ("#soft", "Where the chain is soft", "an estimate standing on an estimate"),
    ("#fizkult", "What reaches FIZKULT.AI", "the door, the list, and the stream that is not there"),
    ("#ours", "Counting load in points instead", "zones, three branches, and one sentence at the end"),
  ],
  "body": """  <h2 id="short">The short answer</h2>
  <div class="answer">
    <p><b>The whole structure rests on three numbers: effort, duration and time.</b> Each workout gets an effort rating from 1 to 10. Effort and duration together give a session its weight. Weights go into two buckets &mdash; the last 7 days and the previous 28 &mdash; and the first is compared with the second.</p>
    <p><b>For popular cardio workouts the watch sets the rating itself.</b> Apple's guide says your heart rate, VO2 max and personal data like age, height and weight are factored into each rating; the launch announcement adds workout data like GPS, heart rate and elevation.</p>
    <p><b>You are meant to overwrite it.</b> Apple describes &ldquo;estimated ratings&rdquo; you can adjust, and names the reasons: stress and soreness. For workout types with no automatic estimate &mdash; strength training is Apple's own example &mdash; you enter the number yourself.</p>
    <p><b>The comparison produces one of five words:</b> well below, below, steady, above, well above. The 28-day baseline is a weighted average taking into account both effort ratings and duration.</p>
    <p><b>So the thing you are editing is not a comment, it is an input.</b> Change an effort rating and you change that session's weight, both buckets, and the word on the scale. It is the only point in the chain you have access to.</p>
    <p><b>What the scheme does not do is tell you whether to train today.</b> It answers &ldquo;is this week harder than usual for me?&rdquo; &mdash; and even at Apple the answer to &ldquo;what should I do&rdquo; lives in a different app.</p>
  </div>

  <h2 id="unit">The unit of account: where a 1-10 rating comes from</h2>
  <p>The scale is named in Apple's launch announcement: an effort rating &ldquo;to track how difficult it was on a scale from 1 to 10&rdquo;. How the watch picks the number is set out in two places, and they complement each other.</p>
  <div class="box">
    <p class="lbl">Apple Watch User Guide, &ldquo;Rate your effort&rdquo;</p>
    <p>&ldquo;After completing a cardio-focused workout, you can adjust estimated ratings of how hard you exercised. Your heart rate, VO2 max, and personal data like age, height, and weight are factored into each rating.&rdquo;</p>
  </div>
  <div class="box">
    <p class="lbl">Apple Newsroom, watchOS 11 announcement</p>
    <p>&ldquo;Popular cardio-based workout types will employ an innovative new algorithm to automatically generate an estimated effort rating, using a combination of data sources like age, height, and weight, alongside workout data like GPS, heart rate, and elevation. Users can also manually adjust this estimate to take into account other factors such as stress or soreness.&rdquo;</p>
  </div>
  <p><b>Three things follow from that list alone.</b></p>
  <p><b>It is a model, not a measurement.</b> No instrument measures how hard a session was, because difficulty is not a physical quantity. The watch takes what it can observe &mdash; heart rate, speed, terrain &mdash; and converts it through a model fitted on other people. Arguing with the output is therefore legitimate: you know things about your state that are not among its inputs.</p>
  <p><b>VO2 max is one of the inputs, which makes this an estimate standing on an estimate.</b> Apple's cardio fitness figure is itself a model output with its own error bars and its own conditions for updating. If yours is stale or was captured in poor conditions, it drags the effort rating with it. That is not a reason to distrust the number; it is a reason to know what is inside it.</p>
  <p><b>Height and weight are inputs, so keep them current.</b> This is the cheapest lever in the entire scheme and almost nobody touches it: a weight entered when the watch was unboxed two years ago keeps participating in every session's arithmetic. The same goes for the heart-rate-affecting medication flag in Health Details, which changes how the pulse response is read.</p>
  <p><b>And a note on sports.</b> Automatic rating is for cardio-focused workouts; strength training is Apple's named example of a type without one, where you enter the number yourself. In a mixed week that means some sessions arrive rated by a model and some rated by you, and they go into the same bucket with no distinction between them. More on that below.</p>

  <h2 id="manual">Rewriting the rating by hand</h2>
  <p>Technically both routes write to the same field. In substance they answer different questions, and the difference is worth naming.</p>
  <p><b>The automatic rating answers &ldquo;what did this cost the body by observable signs&rdquo;</b> &mdash; heart rate, pace, terrain, your anthropometrics and VO2 max. All of it is about the physiological price of the work.</p>
  <p><b>Your edit answers &ldquo;what did it cost me today&rdquo;.</b> Apple names the reasons in plain language: stress and soreness. These are precisely the things a pulse may not show. A session of identical heart rate costs differently on fresh legs and on the fourth day in a row, and only you know which it was.</p>
  <p><b>Three doors, all documented.</b> Right after the session: when you finish, swipe right, tap End, then turn the Digital Crown to indicate your effort. Later on the watch: scroll through the workout summary, tap Effort, make a change. On the phone: Fitness, then Sessions, then the workout, then Effort, drag the slider, tap Update.</p>
  <p><b>The third door is the underrated one.</b> It means you can correct a rating once it has become clear what yesterday actually turned into. A session after which you were asleep by nine and woke up flattened was more expensive than it looked at the finish line.</p>
  <p><b>Now a warning Apple does not give, and this one is ours.</b> If you edit ratings inconsistently &mdash; raising them after hard days and leaving easy ones alone &mdash; you systematically inflate your baseline on exactly the weeks that were hard. The 7-against-28 comparison then stops comparing like with like, because the two sides were measured by different standards. The rule is simple: <b>either edit every session or edit none.</b> A half-formed habit is worse than both extremes.</p>
  <p><b>The same applies to mixed weeks.</b> If part of your week is strength with manual ratings and part is running with automatic ones, you already have two scales in one bucket. The only way to keep them comparable is to give strength sessions the numbers the watch would give a run of similar difficulty. Calibrate yourself once against a familiar run, learn what your own &ldquo;six&rdquo; feels like, and hold to it.</p>

  <h2 id="ratio">Seven days against twenty-eight</h2>
  <p>The user guide states the mechanism in one sentence, and it is worth having exactly:</p>
  <div class="box">
    <p class="lbl">Apple Watch User Guide, &ldquo;Track your training load on Apple Watch&rdquo;</p>
    <p>&ldquo;Training load compares the intensity and duration of your workouts over the last 7 days to what you've done over the previous 28 days. It then classifies your current training load on a scale from well below to well above&mdash;to help you understand the relative strain on your body and decide whether it's sustainable.&rdquo;</p>
  </div>
  <p>The announcement adds two details the guide omits: the 28-day baseline is &ldquo;a weighted average taking into account both the effort ratings and duration of users' workouts over this period&rdquo;, and there are five labels &mdash; well below, below, steady, above, well above.</p>
  <div class="scroll">
  <table>
    <tr><th>Side</th><th>What it is</th></tr>
    <tr><td><b>Acute</b></td><td>The last 7 days: effort and duration of this week's sessions.</td></tr>
    <tr><td><b>Baseline</b></td><td>The previous 28 days, collapsed into a weighted average over effort ratings and duration.</td></tr>
    <tr><td><b>Output</b></td><td>One of five labels: well below / below / steady / above / well above.</td></tr>
  </table>
  </div>
  <p><b>Finding it on the watch:</b> Activity app, tap the training load button, turn the Digital Crown to see the last seven days. Tap your training load below the graph, then a workout for its details. There is also a filter by workout type &mdash; you can look at load for running alone or cycling alone, which for anyone with three sports in a week is the most useful control on the screen.</p>
  <p>One design signal worth noticing: on the current day, the bottom of the training load screen carries your Vitals data, and tapping it takes you into the Vitals app. Apple deliberately places &ldquo;how much I loaded&rdquo; next to &ldquo;how the body took it&rdquo;.</p>
  <p class="note">One further claim lives only in the announcement, and we are repeating rather than endorsing it: the Fitness app on iPhone &ldquo;further details the possible impact on their fitness if they continue to train at that current level, like potential changes in fitness or risk of injury&rdquo;. Apple publishes no method behind an injury-risk statement, so treat that screen as a prompt to think, not as a prediction about your body.</p>

  <h2 id="read">Reading the five words</h2>
  <p>Comparing recent work against habitual work is not Apple's invention &mdash; it is a long-standing idea in sport science, that a sharp departure from what you are used to costs more than the same work built up gradually. Hence the labels.</p>
  <p><b>&ldquo;Above&rdquo; and &ldquo;well above&rdquo; are not verdicts, they are questions about your rate of growth.</b> You have to add load; there is no progress without it. What deserves attention is &ldquo;well above&rdquo; two weeks running, which is a jump rather than a build. The sensible answer to a second such week is a flat week, not a heroic third.</p>
  <p><b>&ldquo;Steady&rdquo; is not a compliment.</b> A month of steady means your 28-day baseline and your current week have converged: you are training exactly as much as you are used to. For holding form that is right. For building towards a race it is a state to leave.</p>
  <p><b>&ldquo;Well below&rdquo; has two opposite meanings and the scale cannot tell them apart.</b> A planned recovery week and a week lost to illness produce the same label. Only you know which happened.</p>
  <p><b>Four things the comparison does not contain.</b></p>
  <ul>
    <li><b>No sleep and no overnight vitals.</b> Training load is computed from workouts and only from workouts.</li>
    <li><b>No absolute level.</b> &ldquo;Above&rdquo; means the same word for someone running twenty kilometres a week and someone running a hundred.</li>
    <li><b>No plan.</b> The scale does not know your marathon is in three weeks and the taper is on schedule.</li>
    <li><b>No answer to &ldquo;what do I do today&rdquo;.</b> Apple sends you elsewhere for that: the readiness score is built from Activity (including workout effort ratings and training load data), Vitals and Sleep &mdash; training load is one input of three.</li>
  </ul>

  <h2 id="soft">Where the chain is soft</h2>
  <p>Four honest places. None of them makes the feature bad; knowing about them is cheaper than discovering them.</p>
  <p><b>The scale is dimensionless.</b> A six is a six &mdash; not watts, not beats, not minutes in a zone. Comparing your numbers with anyone else's is meaningless, and Apple never suggests it. For your own series, dimensionlessness is no obstacle, as long as you rate consistently.</p>
  <p><b>The formula is not published.</b> We know the inputs to the rating and that the 28-day baseline is a weighted average over effort and duration. The actual weights, how a rating becomes a session weight, and where the numeric boundaries between the five labels fall &mdash; Apple does not publish any of it, and we are not going to fill the gap with invention.</p>
  <p><b>Automatic and manual ratings are mixed without a marker.</b> A week in which two runs were replaced by two strength sessions is assembled from numbers you supplied and compared against a month assembled mostly by the watch. The label on such a week says as much about your calibration as about your load.</p>
  <p><b>The 28-day window remembers exactly one month.</b> After three weeks of illness the baseline sags, and the first normal week reads &ldquo;well above&rdquo; &mdash; not because you overloaded, but because there is nothing left to compare against. This is a property of every acute-to-chronic ratio, not an Apple defect. In that specific moment the label is the thing to ignore, and how you feel is the thing to follow.</p>
  <p class="note">What we are not asserting here: whether the effort rating is written into Health as a separate quantity and in what form, which algorithm computes the weights, and which watch models and system versions have training load. Apple maintains a separate feature-availability page; check that and your own Activity screen.</p>

  <h2 id="fizkult">What reaches FIZKULT.AI</h2>
  <p>We are a Telegram coach for endurance athletes, and this section is checkable in our source.</p>
  <p><b>The door is open to everyone.</b> Apple Health sits in our code's list of open connections on the &ldquo;Watches and data&rdquo; screen, beside Zwift and Google Health. No allowlist, no tier, no application. The bot issues a one-time code <b>in a private chat only</b> &mdash; a check in the handler. It lives one hour and goes into the Junction Vital Connect app on your iPhone together with the Health permissions. The phone is a required link in the chain: the watch writes into Health, the app carries it out.</p>
  <p><b>And the honest part: Apple's branded numbers do not travel. Measurements do.</b> The 1-10 effort ratings, the above / well above labels and the readiness score are not in the feed &mdash; they are computed and displayed inside Apple's own apps. What our intake accepts:</p>
  <div class="scroll">
  <table>
    <tr><th>What we accept</th><th>Where it lands in load</th></tr>
    <tr><td><b>Workout:</b> sport, start and end, moving time, distance, average and max heart rate, calories, elevation gain, average speed, average and weighted power</td><td>time and sport feed the second branch of the calculation; average heart rate is a check on the source itself</td></tr>
    <tr><td><b>Time-in-heart-rate-zone buckets</b> in the session summary, when the source sends them</td><td>the main input: a session's price in points is computed from these</td></tr>
    <tr><td><b>Daily totals:</b> steps, distance, active and basal calories, floors</td><td>the background of the day beyond the session</td></tr>
    <tr><td><b>Sleep</b> with stages / <b>heart rate</b> / <b>HRV</b> / <b>respiratory rate</b> / <b>blood oxygen</b> / <b>stress</b></td><td>the other half of morning readiness, which is where freshness sits</td></tr>
    <tr><td><b>VO2 max estimate</b> / <b>weight</b> and body composition / <b>profile</b></td><td>printed as last known value with its own date</td></tr>
  </table>
  </div>
  <p class="note">That is what the pipeline accepts. What reaches you depends on the switches in Health: permission is granted per data type, and a switch left off looks to the receiving app like emptiness rather than an error. After connecting, check Health, then Sources.</p>
  <p><b>One boundary named in advance.</b> Apple Health does not hand over a second-by-second workout record &mdash; that is our own measurement against the resource catalogue: workouts are offered, a per-second stream is not. For load this changes almost nothing, because load is computed from the summary. But any line that needs the second-by-second trace is unavailable on such a recording. The summary does not hang waiting: where a provider offers no stream at all, the completed summary goes into the analysis queue rather than waiting for something that will never arrive.</p>

  <h2 id="ours">Counting load in points instead</h2>
  <p>Here is the difference the whole page has been building towards, and it is a difference of foundation rather than of branding.</p>
  <p><b>Apple's chain begins with a judgement.</b> Effort rating 1 to 10, generated by a model from heart rate, VO2 max and your anthropometrics, editable by you, multiplied by duration.</p>
  <p><b>Ours begins with a stopwatch.</b> The currency is Edwards TRIMP points, and the choice is stated rather than implied. A session's price comes from the time spent in six heart rate buckets: minutes in a bucket multiplied by its weight &mdash; 0 below half of maximum, then 1, 2, 3, 4 and 5 in the topmost. Add them up and you have the points. The buckets arrive ready-made from the data provider; we do not build our own layer of arithmetic over the raw pulse.</p>
  <p><b>Three consequences of that choice.</b> First, nothing in the sum is editable by hand, because nothing in it is an opinion. Second, VO2 max is not a term anywhere in it, so a stale cardio fitness estimate cannot propagate into your weekly picture. Third &mdash; and this is the cost, which we name ourselves &mdash; the buckets are built from a maximum heart rate we do not know, and wrist optics clip the peak, so the upper buckets may be biased. That is a caveat for reading, not a reason to stop counting.</p>
  <p><b>When the buckets are absent, a second branch runs, and it is marked.</b> An hour at threshold costs 240 Edwards points, and the estimate is computed from that anchor: hours of time multiplied by 240, multiplied by the square of a sport intensity coefficient (run 0.75, bike 0.70, swim 0.72, strength 0.55, anything else 0.50). The coefficient is taken from the definitions of the scales themselves rather than fitted to our data. A price arrived at this way travels with an <i>estimated</i> flag, and the share of estimated points in a week is known &mdash; so that nobody is told they are fresh when half their week was costed by duration alone.</p>
  <p><b>A third branch: the session does not enter the sum at all</b>, when there are neither buckets nor time. And that is not a zero: zero means you rested, not that we do not know what it cost. A day with workouts none of which could be priced simply does not move the accumulation, in either direction.</p>
  <p><b>Two constructions sit above the daily sum, answering different questions.</b></p>
  <div class="scroll">
  <table>
    <tr><th>Quantity</th><th>How</th><th>The question it answers</th></tr>
    <tr><td><b>Fitness</b></td><td>smoothing with a 42-day constant</td><td>how much work you carry in general</td></tr>
    <tr><td><b>Fatigue</b></td><td>smoothing with a 7-day constant</td><td>how much you have taken on just now</td></tr>
    <tr><td><b>Freshness</b></td><td>fitness minus fatigue</td><td>what state you are in today</td></tr>
    <tr><td><b>Acute to chronic ratio</b></td><td>mean over 7 days divided by mean over 28</td><td>whether you built up too steeply</td></tr>
  </table>
  </div>
  <p>The last row is the same idea as Apple's, with one difference: for us it stays a number and serves as the gate on a message, rather than becoming a label on a screen. The first three are a model that has no equivalent anywhere in Apple's apps.</p>
  <p><b>On the cold start, because it is the classic trap in this kind of arithmetic.</b> Fitness and fatigue do not begin at zero. Fatigue with a 7-day constant catches up quickly and fitness with a 42-day constant does not, so in the first weeks freshness would mechanically dive deep into the negative &mdash; and the product would tell someone who merely connected last week that they are overloaded. Both quantities are therefore seeded with the average daily load over the days we know, and the number travels with a count of how many days actually stood behind it.</p>
  <p><b>How it reaches you, and the gates.</b> There is no &ldquo;acute to chronic ratio&rdquo; line on any screen, and we do not show you an acronym. A message arrives instead. This is the product's own English text, with the ratio filled in as an example:</p>
  <div class="msg">
    <p><b>You've built up fast</b> <span class="note">example · the product's own text, the ratio is a placeholder</span></p>
    <p>The last seven days carry 1.7 times the load of your usual four weeks. I'm counting from your own workouts, not from someone else's norm.</p>
    <p>Building up is right, but not this steeply and not two weeks running. Here's what I'd do: don't add anything this week. Keep the volume where it is and watch your morning readiness &mdash; if it holds, you can keep growing.</p>
  </div>
  <p><b>The gates on that message are stated as numbers, and there are five.</b></p>
  <ul>
    <li><b>Ratio threshold</b> &mdash; above 1.5. Below it the product stays quiet: building up is normal.</li>
    <li><b>Volume threshold</b> &mdash; fitness no lower than 5 points. On a small base the ratio is noisy, and someone two workouts into their history would get a false spike.</li>
    <li><b>A second door for the same occasion</b> &mdash; freshness below &minus;20, which is about accumulated fatigue rather than rate of growth.</li>
    <li><b>Cooldown</b> &mdash; not more than once every 72 hours.</li>
    <li><b>Quiet hours and the daily allowance</b> &mdash; nothing goes out between 22:00 and 05:30 your local time, and cheap messages are capped at three a day on Pro and during the trial week, one a day on Basic, with weekly ceilings of seven and three. On Light these messages do not arrive at all: proactive touches work from a named list of tiers, and Light is not on it.</li>
  </ul>
  <p><b>And where load meets the rest.</b> Load balance enters morning readiness with a weight of 0.20, beside HRV at 0.30, stress at 0.20, resting heart rate at 0.15 and sleep duration at 0.15. So &ldquo;I loaded a lot&rdquo; and &ldquo;the body took it like this&rdquo; combine into one number instead of living on two screens. The weights are said out loud because they are a decision, not a law of nature.</p>
  <p><b>Tier gates, so there is no surprise.</b> The morning message arrives on every paid level and during the trial week; the judgements inside it &mdash; baseline beside the number, colour mark, worded level and the model's words &mdash; are not included on Light, which sells measurements without judgements. A breakdown of an individual workout behind the <span class="mono">AI breakdown</span> button is open on Basic up to three per calendar week, and on Pro and during the trial week with no weekly cap. Levels and prices are on the <a href="/en/pricing">pricing page</a>.</p>
""",
  "faq": [
    ("What scale does Apple Watch use to rate workout effort?",
     "From 1 to 10, as named in Apple's watchOS 11 announcement. For cardio-focused workouts the watch generates the rating itself and you can adjust it; for types without an automatic estimate, strength training being Apple's example, you enter it yourself at the end of the session."),
    ("What goes into the automatic effort rating?",
     "Per Apple's user guide: your heart rate, VO2 max, and personal data like age, height and weight. The announcement adds workout data such as GPS, heart rate and elevation. So it is a model rather than a direct reading: there is no physical quantity called difficulty, and it has to be inferred from what can be observed."),
    ("Should I edit the rating by hand?",
     "Yes, if you do it consistently. Apple names the reasons itself: stress and soreness, which a pulse may not show. But edit either every session or none. The habit of raising ratings only after hard days inflates your baseline on precisely the weeks that were hard, and the 7-against-28 comparison stops comparing like with like."),
    ("Can I change a rating after the fact?",
     "Yes, and it is the most useful of the three doors. On the watch, scroll through the workout summary, tap Effort and change it. On the phone: Fitness, Sessions, the workout, Effort, drag the slider, Update. A session after which you were asleep by nine cost more than it looked at the finish."),
    ("How exactly is training load calculated?",
     "The user guide says training load compares the intensity and duration of your workouts over the last 7 days to what you did over the previous 28, then classifies the result on a scale from well below to well above. The announcement adds that the 28-day baseline is a weighted average taking into account both effort ratings and duration, and that there are five labels: well below, below, steady, above, well above."),
    ("Is well above a bad thing?",
     "Not in itself: you have to add load or there is no progress. What deserves attention is well above two weeks running, which is a jump rather than a build. The sensible response to a second such week is a flat week, not a heroic third."),
    ("Why does it say well above right after I was ill?",
     "Because the baseline window remembers exactly one month. Three weeks without training sags the baseline, so the first normal week looks like a spike, not because you overloaded but because there is nothing left to compare against. This is a property of every acute-to-chronic ratio rather than an Apple defect. In those weeks, follow how you feel and ignore the label."),
    ("Can I see training load for running only?",
     "Yes. On the training load screen in the Activity app there is a filter by workout type: choose the type and turn the Digital Crown to see load for it over the last seven days. For anyone with three sports in a week it is the most useful control on the screen."),
    ("Do the effort rating and the load label reach FIZKULT.AI?",
     "No. Measurements travel, branded numbers do not: sport, time, distance, average and max heart rate, calories, elevation gain and speed arrive, plus time-in-heart-rate-zone buckets when the source sends them. The 1-10 effort ratings, the above and well above labels and the readiness score are not in the feed. We compute our own load, in Edwards TRIMP points."),
    ("What is the difference between your load and Apple's?",
     "The foundation. Apple's chain starts with an effort rating a model guesses and you may rewrite; ours starts with seconds spent in six heart rate buckets, weighted 0 to 5 and summed into Edwards TRIMP points. Every day is marked with how it was priced, measured or estimated from duration, and above the sum sit fitness (42-day constant), fatigue (7-day) and freshness as their difference. We compute the 7-to-28 ratio too, but show it as a sentence and only once it has crossed a threshold."),
    ("When does the message about building up too fast arrive?",
     "When the ratio of the last seven days to the previous twenty-eight is above 1.5 and fitness is at least 5 points, the second condition guarding against a false spike on a small base. A second door for the same occasion is freshness below minus 20. It repeats no more than once every 72 hours, nothing goes out between 22:00 and 05:30 your local time, and cheap messages are capped at three a day on Pro and the trial week and one on Basic. On Light they do not arrive at all."),
    ("What of this do I get on my level?",
     "The first seven days are full Pro. The morning message then arrives on every paid level, but the judgements inside it are not included on Light, which sells measurements without judgements. A breakdown of an individual workout is open on Basic up to three per calendar week, and on Pro and during the trial week with no weekly cap. Current prices are on the pricing page."),
  ],
  "sources": '<p>Everything stated about Apple comes from Apple\'s own pages, each opened and read by us on 29 December 2026. <b>The definition of training load, the comparison of 7 days with 28, the well below to well above scale, the path to the screen in Activity, the filter by workout type and the link through to overnight vitals</b> &mdash; Apple Watch User Guide, <a href="https://support.apple.com/guide/watch/track-your-training-load-apde4c07a6cf/watchos">Track your training load on Apple Watch</a> (checked 29 December 2026). <b>The composition of the effort rating and the three ways to change it</b> &mdash; same guide, <a href="https://support.apple.com/guide/watch/start-a-workout-apdd16e8761a/watchos">Start a workout on Apple Watch</a>, section &ldquo;Rate your effort&rdquo; (checked 29 December 2026). <b>The 1 to 10 scale, the algorithm for popular cardio types, GPS and elevation among the inputs, editing for stress or soreness, manual entry for strength training, the 28-day weighted average, the five labels, and the Fitness app statement about potential changes in fitness or risk of injury</b> &mdash; <a href="https://www.apple.com/newsroom/2024/06/watchos-11-brings-powerful-health-and-fitness-insights/">watchOS 11 announcement</a>, 10 June 2024 (checked 29 December 2026). <b>The composition of the readiness score, which includes workout effort ratings and training load data, and its safety caution</b> &mdash; user guide, <a href="https://support.apple.com/guide/watch/readiness-flx4gnzby346/watchos">Use the Readiness app on Apple Watch</a> (checked 29 December 2026).</p><p class="src"><b>On checking these addresses.</b> <span class="mono">support.apple.com/guide/</span> answers 200 for invented topic paths as well as real ones: we requested a fabricated topic slug on that same domain and it redirected to the guide\'s welcome page while still returning 200. A status code proves nothing there, so each page above was confirmed by its body text, which is also the source of every quotation here.</p><p>What Apple does not publish, and so is not on this page: the formula that turns effort and duration into a session weight, the weights of the 28-day baseline, the numeric boundaries between the five labels, and the list of models supporting training load. Conclusions that are ours rather than Apple\'s are marked as such in the text: the cost of inconsistent rating edits, calibrating strength sessions against a familiar run, reading well below in two senses, and the behaviour of the scale after a layoff.</p><p>Everything stated about FIZKULT.AI is <b>verified against the product source on 29 December 2026</b>, on branch origin/main at <span class="mono">c9b03487c</span>: Apple Health in the list of open connections, the one-time code issued in private chat only, the accepted resource list and workout summary fields, the absence of a per-second stream from Apple HealthKit and the separate route of a completed summary into the analysis queue, the Edwards TRIMP formula over six buckets and their weights, the caveat about an unknown maximum heart rate, the estimate branch anchored at 240 points for an hour at threshold with its sport coefficients, the third branch that is not a zero, the 42-day and 7-day smoothing constants, freshness as their difference, the ratio of 7-day to 28-day means, seeding rather than a zero start, the message thresholds of 1.5 and 5 points, the freshness threshold of minus 20, the 72-hour cooldown, quiet hours from 22:00 to 05:30, the daily and weekly ceilings by tier and the tier whitelist that excludes Light, the morning readiness weights, the tier room table with its separate judgements table, and the weekly cap of three workout breakdowns on Basic. The quoted message is the product\'s English locale string. <span class="note">FIZKULT.AI is an independent service. Apple, Apple Watch, iPhone, Vital Connect, Junction and Telegram are marks of their owners; we are not affiliated with them and are not endorsed by them.</span></p>',
  "cta_h2": "Connect Apple Health and get load in points, not in an adjective",
  "cta_kicker": "FIZKULT.AI / Apple Watch",
  "cta_body": '<p>Seven days of full Pro. The bot issues a one-time code in a private chat and it lives for an hour: enter it in Vital Connect on your iPhone and allow access to Health. After that every workout gets a price in Edwards TRIMP points, computed from time spent in heart rate zones &mdash; or, when no zones arrived, from duration and sport, and marked as such. When your recent week pulls more than one and a half times away from your usual four, the product says so itself, in words, with something to do about it.</p>',
  "start": "site_en_apple_watch_training_load",
  "back_extra": ' &middot; <a href="/en/apple-watch-vitals">Apple Watch Vitals</a> &middot; <a href="/en/apple-watch-vo2-max">Apple Watch VO2 max</a> &middot; <a href="/en/garmin/training-load">Training Load on Garmin</a> &middot; <a href="/en/garmin/training-status">Training Status</a> &middot; <a href="/en/pricing">Pricing</a>',
}
