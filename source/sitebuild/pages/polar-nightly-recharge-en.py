PAGE = {
  "slug": "polar-nightly-recharge",
  "lang": "en",
  "alt": "polar-nightly-recharge",
  "date": "2026-12-29",
  "modified": "2026-12-29",
  "title": "Polar Nightly Recharge: what the white paper says and the screen doesn't",
  "desc": "Nightly Recharge is not an average of two halves. Polar's own white paper states that ANS charge outweighs sleep charge, names the exact four-hour window, defines the usual level as minus two to plus two with outliers removed, and admits the feature cannot recognise chronic stress. None of that is on the status screen.",
  "ogdesc": "Two halves, unequal weight: Polar writes that if ANS charge is much below your usual level, the status goes red regardless of what sleep charge says. The support page never mentions it. The white paper does.",
  "kicker": "FIZKULT.AI · Device explainers · Polar",
  "h1": "Polar Nightly Recharge: what the white paper says and the screen doesn't",
  "lead": "Nightly Recharge looks like a battery gauge, and that reading is wrong. It is two separate overnight measurements, and Polar has published two documents about them that do not say the same amount: a support article most people find, and an eight-page white paper from Polar Research and Technology that almost nobody opens. The useful detail is in the PDF. It names the exact measurement window, defines the usual band in numbers, states that the two halves do not carry equal weight, and admits a limitation that changes how you read the feature inside a hard block.",
  "about": ["Polar", "Nightly Recharge", "Recovery and sleep"],
  "router": [
    ("#short", "Short answer", "two measurements, unequal weight, one relative scale"),
    ("#veto", "ANS charge outranks sleep charge", "the asymmetry the screen never shows"),
    ("#window", "Four hours, starting thirty minutes after you fall asleep", "and the three numbers inside them"),
    ("#baseline", "What your usual level is made of", "28 days, minus two to plus two, outliers removed"),
    ("#promises", "What Polar claims, and what it writes against itself", "including the absence of a gold standard"),
    ("#missing", "When no status appears at all", "five causes, four of them mechanical"),
    ("#exports", "Getting the number out of Polar Flow", "what the two export lists leave out"),
    ("#us", "What reaches us, and through which door", "the gate named, and our own morning number"),
    ("#read", "Reading a low number without turning it into a label", "a timeframe and a fork"),
  ],
  "body": """  <h2 id="short">Short answer</h2>
  <div class="answer">
    <p><b>Nightly Recharge combines two overnight measurements, and they do not count equally.</b> ANS charge describes how far your autonomic nervous system settled during a four-hour block early in the night; sleep charge compares the whole night's sleep score with your own recent nights. The white paper then says what the support article leaves out: "The ANS charge has more weight than the sleep charge ... if the ANS charge is much below the user's usual level, the nightly recharge status is in red regardless of what the sleep charge is."</p>
    <p><b>The scale is relative, and it is relative to you.</b> Zero on ANS charge is your ordinary night, not an empty tank: Polar defines the usual band as minus two to plus two, built from "the average and multiples of standard deviation of the measurements from the past 28 days", outliers excluded. Asked whether you should chase a permanently green status, Polar answers no - "you should also see red and orange in your battery every now and then."</p>
    <p><b>The label is wider than the thing it labels.</b> ANS charge sounds like a direct reading of the nervous system; by Polar's description it blends heart rate, variability as RMSSD and breathing rate, with heart rate weighted most and breathing rate least. The validity section is equally direct about the ceiling on all of it: "There is no gold standard method for assessing recovery."</p>
  </div>

  <h2 id="veto">ANS charge outranks sleep charge</h2>
  <p>Take one thing from this page and take this one. The support article calls the status a combination of the two scores, which reads like an average and is treated as one. The white paper gives the actual rule.</p>
  <div class="box">
    <p class="lbl">Polar, Nightly Recharge white paper, section 3.4, verbatim</p>
    <p class="note">"Compromised, 'the yellow status' indicates slightly weakened recovery. It is given, for instance, if the sleep charge is much below the user's usual level and the ANS charge is at the usual level or higher than that. ... The ANS charge has more weight than the sleep charge in interpreting that something is up. For instance, if the ANS charge is much below the user's usual level, the nightly recharge status is in red regardless of what the sleep charge is."</p>
  </div>
  <p><b>Side by side, the asymmetry is complete.</b> A badly broken night with a calm nervous system buys yellow. A long, calm night with a disturbed nervous system still gets red. One half can veto the status; the other cannot. <i>Our read, not Polar's:</i> a red morning is therefore a statement about the first part of the night - yesterday, the evening session, the alcohol, the fever coming on - and not primarily about how long you slept. Reach for the sleep explanation first and you are reaching for the half that could not have caused it.</p>
  <div class="scroll">
  <table>
    <tr><th>Component</th><th>What is measured</th><th>When</th><th>How it is expressed</th></tr>
    <tr>
      <td><b>ANS charge</b></td>
      <td>Heart rate, variability (RMSSD) and breathing rate blended with unequal weights, all three from beat-to-beat intervals read optically at the wrist.</td>
      <td>A four-hour block starting thirty minutes after you fall asleep.</td>
      <td>Minus ten to plus ten; usual level minus two to plus two.</td>
    </tr>
    <tr>
      <td><b>Sleep charge</b></td>
      <td>Sleep score, a 1-100 average of six components grouped under amount, solidity and regeneration.</td>
      <td>The whole night.</td>
      <td>Five steps, much below usual to much above usual. Usual is the 28-day average plus or minus roughly three units.</td>
    </tr>
    <tr>
      <td><b>Nightly Recharge status</b></td>
      <td>The two combined, ANS charge weighted more heavily.</td>
      <td>-</td>
      <td>Six steps: very poor, poor, compromised, OK, good, very good.</td>
    </tr>
  </table>
  </div>

  <h2 id="window">Four hours, starting thirty minutes after you fall asleep</h2>
  <p>The support article says the parameters are measured "during roughly the first four hours of your sleep". The white paper is exact: "The three parameters are measured during a 4-hour period starting at 30 minutes after falling asleep." Those thirty minutes are not a rounding detail if you have wondered why a restless first half-hour did not wreck the score.</p>
  <p><b>Why four hours rather than the whole night.</b> The window "has been used in several studies", and hour-by-hour analyses show early-sleep measurements reflect insufficient recovery from work and exercise more sensitively. Then Polar labels its own contribution: "This is supported by our own unpublished findings that the selected 4-hour period ... is more sensitive to reflect recovery than the whole sleep period." The support article states the conclusion; the white paper keeps the word unpublished. <b>Why at night at all</b> is the cleanest argument in the document, and it applies to every wearable: "Sleep is a somewhat controlled and repeatable condition in terms of signal quality, posture, mental state, environment and time of day."</p>
  <div class="box">
    <p class="lbl">The three parameters, in Polar's terms</p>
    <p class="mono">heart rate · heart rate variability (RMSSD) · breathing rate</p>
    <p class="note">Heart rate: four-hour average; normal adult range given as roughly 40 to 100 bpm, athletes asleep closer to 40, with the advice to compare your own nights rather than other people's. Variability: RMSSD over the same window, which "can vary greatly from individual to individual, ranging from values anywhere between 20 and 150 ms". Breathing rate: calculated from the same intervals through respiratory sinus arrhythmia; 12 to 20 breaths per minute is typical at rest, the four-hour average is "typically quite stable from night to night", and values higher than usual "may indicate a fever or impending illness".</p>
  </div>
  <p><b>The weights run one way and Polar states it plainly:</b> "Most weight is given to heart rate and least weight to breathing rate." To push ANS charge up, heart rate has to be lower than usual, variability higher, breathing rate lower.</p>
  <p><i>Our read:</i> this is where the name and the content part company. If ANS charge dropped, look at overnight heart rate before variability, purely because heart rate carries more of the blend - which also means ANS charge and "overnight HRV" are not synonyms. Polar is careful here too: HR and HRV give "a valid tool to indirectly estimate the ANS control of the heart". Indirectly is Polar's word, not our hedge.</p>

  <h2 id="baseline">What your usual level is made of</h2>
  <p>"Relative to your usual level" contains three timeframes, and mixing them up is the commonest way to misread the feature. <b>28 days</b> is the comparison window for both halves, and it rolls, so your usual level travels with you. <b>Three nights</b> worn with three successful sleep measurements is how long before any status appears; the raw parts are visible before that. <b>Four hours</b> is the floor on sleep length.</p>
  <p><b>The band is defined, not merely described.</b> ANS charge: "from -10 to +10 with usual level being from -2 to +2 ... based on the average and multiples of standard deviation of the measurements from the past 28 days. Outliers are excluded when forming the scale." Sleep charge: "The user's usual level is a 28-day average plus or minus roughly 3 units."</p>
  <p><b>And here is the limitation Polar publishes about itself,</b> which we would otherwise have had to offer as our own inference. Section 5, Limitations: "Nightly Recharge is not able to recognize chronic stress. It is possible that the user starts tracking his/her recovery during a stressful period. Chronic stress is not revealed by the Nightly Recharge status as each night's measurements are compared to the user's usual level - that actually is unusual in this case." Section 3.4 gives the way out: "as the user's usual level is updated continuously, it starts to reflect the user's normal situation when (s)he has been better for a couple of weeks."</p>
  <p><i>Our read:</i> that is the rolling-window problem stated by the manufacturer, and it cuts both ways. Three weeks into a heavy block, tired becomes your usual, and the first genuinely easy week reads as "much above usual" - a flattering number produced by a depressed baseline rather than by recovery. The same property keeps the feature quiet exactly while a slow slide is underway, because the baseline slides with it. Not a defect in Polar's implementation: a property of every relative scale on a rolling window, ours included. The honest response is to watch the raw parameters alongside the status, not instead of it.</p>

  <h2 id="promises">What Polar claims, and what it writes against itself</h2>
  <p>Reading someone else's documentation means separating what the maker measures, what it concludes, and what the reader assumes on top.</p>
  <div class="scroll">
  <table>
    <tr><th>Stated by Polar</th><th>Not claimed by Polar</th></tr>
    <tr>
      <td>Show how well your body coped with overall stress lately, with daily tips on exercise, sleep and energy levels.</td>
      <td>Name the cause. "Nightly Recharge cannot separate sources of stress." A hard day at work, a hard session and a late party land in the same bucket.</td>
    </tr>
    <tr>
      <td>Compare your night with your own 28-day usual level.</td>
      <td>Compare you with anyone else, or let fitness level into the scale. Low heart rate and high variability do go with high fitness in absolute terms, but that buys no free green status.</td>
    </tr>
    <tr>
      <td>Blend heart rate, variability and breathing rate with unequal weights.</td>
      <td>Deliver a direct reading of nervous-system state. Polar's wording is that heart rate and HRV indirectly estimate autonomic control of the heart.</td>
    </tr>
    <tr>
      <td>Give an exercise tip every day.</td>
      <td>Give a sleep tip every day: that one arrives when you slept worse than usual. The energy tip appears when either charge is much below usual.</td>
    </tr>
    <tr>
      <td>Stage sleep against polysomnography, and measure you with nothing required but wearing the watch.</td>
      <td>Point you at a published check of the staging, or at an end-to-end validation. For Sleep Plus Stages it is "the unpublished results of an independent validation study"; for recovery as a whole, "There is no gold standard method for assessing recovery."</td>
    </tr>
  </table>
  </div>
  <p><b>Two names this is routinely confused with.</b> Nightly Recharge is not <a href="/en/garmin/body-battery">Body Battery</a> and not <a href="/en/garmin/training-readiness">Training Readiness</a>: a different manufacturer, a different input set, different rules, and conclusions do not transfer between scales that merely look alike.</p>
  <p><b>And one confusion inside Polar's own range.</b> Recovery Pro can give a different verdict about the same morning, and Polar explains rather than picks a winner: both read autonomic function through the same RMSSD metric but measure it under different conditions and mix it with different metrics. The directions differ too - in Nightly Recharge lower heart rate and higher HRV mean better recovery, while in Recovery Pro cardio recovery counts as incomplete if HRV lands either below or above your normal range, "because several studies have reported both, increased and decreased HRV values during extremely strenuous training loads". Disagreement is not malfunction.</p>

  <h2 id="missing">When no status appears at all</h2>
  <p>A blank field alarms people more than a bad number. Polar lists the causes identically on the description page and in the FAQ -</p>
  <ul>
    <li>the watch was not worn for three consecutive nights and you did not get three successful sleep measurements;</li>
    <li>your sleep time was less than four hours;</li>
    <li>continuous heart rate measurement was not enabled on the watch;</li>
    <li>the watch was not worn correctly;</li>
    <li>your sleep was too restless.</li>
  </ul>
  <p>For anyone avoiding continuous heart rate because of battery life, the FAQ has a setting: Settings, General Settings, Continuous HR tracking, Night-time only - with Polar's advice to set tracking to begin at the earliest time you might go to bed.</p>
  <p><b>Our practical conclusion.</b> Four of the five causes are wearing and configuration, so they are fixed once and stay fixed. An occasional gap is the night; a systematic gap is not worth theorising about. Check the setting and the fit of the band first, and treat missing nights as a signal only once both are ruled out.</p>

  <h2 id="exports">Getting the number out of Polar Flow</h2>
  <p>This section matters for what is absent from it. Polar Flow publishes two export lists, one per phone platform, and Nightly Recharge is in neither.</p>
  <div class="scroll">
  <table>
    <tr><th>Destination</th><th>What Polar lists as synced</th><th>What is not on the list</th></tr>
    <tr>
      <td><b>Health Connect (Android)</b></td>
      <td>Active and total calories, distance, exercise with start and end times and laps, exercise route, heart rate during workouts, oxygen saturation, sleep with times and stages from Polar sleep phases, speed, steps per day - plus height, resting heart rate, VO2 max and weight, all four marked "physical settings".</td>
      <td>Nightly Recharge, ANS charge, sleep score, overnight variability. The resting heart rate and VO2 max on the list come from your profile, not from an overnight measurement.</td>
    </tr>
    <tr>
      <td><b>Apple Health (iOS)</b></td>
      <td>Active energy, heart rate during workouts, resting energy, sleep analysis with duration and the times you fell asleep and woke, steps, weight from the Flow settings, workouts with type, duration, distance and times.</td>
      <td>Sleep stages are not named here, and Polar states that continuous heart rate is not synced. The exchange is one way: Flow to Health, never back.</td>
    </tr>
  </table>
  </div>
  <p><b>One documented trap on the Apple side.</b> Health may ignore data it already holds if Polar Flow is not ranked first under Data Sources and Access for that metric. Polar's fix: open the metric in Health, scroll to Data Sources and Access, drag Polar Flow to the top.</p>

  <h2 id="us">What reaches us, and through which door</h2>
  <p><b>The door first, unsoftened.</b> Polar in FIZKULT.AI sits behind an allowlist. The button is built and works: it has a label, the "Watch and data" screen can draw it, the tap is handled, the Polar Flow sign-in page is issued. Both sides ask the same question first - the drawing and the tap - and the answer comes from a list of Telegram IDs the product's owner maintains. An empty list admits nobody, the owner included: a working state meaning the door is shut, not a forgotten setting. There is no application route; opening Polar to everyone means moving it out of the gated group by a recorded decision, the way Zwift and Google Health were moved out before it. A second switch can pause this one provider separately. Whether the door is open for you is shown inside the bot, not here. Open to everyone today: Garmin, Zwift, Google Health, and Apple Watch through HealthKit.</p>
  <p><b>What arrives when it opens.</b> The connection screen warns that Polar does not import past workouts, though past nights of sleep can arrive. From a night we read duration and four stages, plus overnight variability, resting heart rate, efficiency and breathing rate when the provider sends them. On our source acceptance map this provider carries a synthetic workout-summary run; the live link, workout history and the per-second stream still await real runs.</p>
  <p><b>The roundabout route, same honesty.</b> Polar Flow writes to Health Connect and Apple Health, and our Google Health door is open to everyone - a live read-only check on 3 December 2026 pushed fifty historical workout records through one working Google Health link, thirty-eight Garmin-labelled and twelve WHOOP-labelled. But the chain from Polar Flow onward has not been run end to end, and our route matrix says so. We name the route; we do not sell it.</p>
  <p><b>What we do with a night ourselves is not gated at all.</b> Our morning readiness is built from five components with published weights: variability 0.30, load balance 0.20, stress 0.20, resting heart rate 0.15, sleep duration 0.15. Each is mapped onto a scale where 50 means "exactly your usual", measured against your own baseline rather than an age table; fewer than two components and there is no number, because a composite of one is that one wearing a borrowed name. A provider's finished sleep score never goes inside, and that is a bar in the code: we may name it alongside, not fold it in. <i>Our read:</i> which is why our readiness and a manufacturer's status are not obliged to agree - two numbers that stay comparable turn their disagreement into information.</p>
  <p><b>Our timeframes are longer than Polar's 28 days:</b> a lagged sixty-day window using the median, so one wrecked night does not move it, and comparisons start printing at fourteen nights for resting heart rate and twenty-one for overnight variability and sleep. When the same night arrives from two watches we do not average them - the average of two devices is a number neither displayed. What your plan buys: the Morning arrives on every paid level, but judgements - the model's words, the baseline beside a number, the colour mark, the level wording - belong to the trial week, Basic and Pro, and Light buys the measurements without them. The "My data" screen is open on every level and baselines are stripped from it without judgements, so "the number is visible to everyone" is true while "the baseline beside the number is visible to everyone" is not. Figures are on the <a href="/en/pricing">pricing page</a>.</p>

  <h2 id="read">Reading a low number without turning it into a label</h2>
  <p>"Status below usual" is an observation. The work starts where it becomes a decision about today.</p>
  <p><b>Step one: find which half dropped.</b> Given the weighting above, this is not optional. Sleep charge down is a question about the night - bedtime, wakings, drift. ANS charge down is a question about yesterday and last evening, and because it can put the status in red on its own, it explains most red mornings. Polar's list of what keeps heart rate up early in the night: mental or physical stress, exercising late, illness, alcohol - plus, in the white paper, caffeine, travel, altitude, hot climate and medication.</p>
  <p><b>Step two: look at breathing rate on its own.</b> It is the only one of the three Polar makes a strong claim about - normally stable from night to night, with values higher than usual possibly indicating a fever or impending illness. <i>Our read:</i> that is exactly why it carries the smallest weight in the formula and the largest value to a human reader. A signal that rarely moves is worth attention on the nights it moves.</p>
  <p><b>Step three: one day is one day.</b> Two poor nights after a hard Tuesday are the price of Tuesday, not a reason to rewrite the week. The conversation starts when the series does not come back: resting heart rate above your usual several nights running, overnight variability not rebounding after easy days, fatigue outliving them too. Then the coach's conclusion is worth saying out loud - it looks like you have overreached and it is time to unload: drop volume and intensity for several days and watch whether the overnight numbers return. And the fork that must travel with it: if a couple of weeks does not bring the series back, or something else joins it - sleep, weight, mood, breathlessness at a pace that never used to cost you anything - see a doctor, because that picture is not produced by training alone. This is a coach's read, not a medical one.</p>
  <p>The same physiology from the other major ecosystem: <a href="/en/garmin/hrv-status">HRV Status</a> and <a href="/en/garmin/sleep-score">Sleep Score</a>.</p>
""",
  "faq": [
    ("Is Nightly Recharge an average of ANS charge and sleep charge?",
     "No, and this is the detail that changes how you read a red morning. Polar's white paper states that ANS charge carries more weight when the status is interpreted, and gives the extreme case outright: if ANS charge is much below your usual level, the status is red regardless of what sleep charge says. The reverse does not hold - a badly broken night with a calm nervous system is given as an example of the yellow status, not the red one."),
    ("How is ANS charge different from heart rate variability?",
     "Variability is one of three inputs; the others are heart rate and breathing rate. The weights are unequal and Polar names the order: most weight to heart rate, least to breathing rate. ANS charge and overnight variability therefore move together most nights without being the same number, and a night where heart rate in particular drifted pulls ANS charge further than an equally sized move in variability would."),
    ("When exactly does the four-hour measurement start?",
     "Thirty minutes after you fall asleep. The support article rounds this to roughly the first four hours of sleep; the white paper gives the precise definition. The reason for an early window rather than the whole night is that early-sleep measurements reflect insufficient recovery more sensitively, which Polar supports partly with published studies and partly with findings it labels unpublished."),
    ("Is an ANS charge of zero bad?",
     "No, it is your ordinary night. The scale runs from minus ten to plus ten and Polar defines the usual band as minus two to plus two, built from the average and multiples of the standard deviation of your past 28 days with outliers removed. Because the window rolls, a zero in a heavy block and a zero on holiday are different states wearing the same label."),
    ("Should I aim for a green status every day?",
     "Polar answers this itself, and the answer is no. The comparison is with your own night-to-night variation, combining training with work and family does not always leave room for recovery, so fluctuation is normal and in Polar's wording you should see red and orange in your battery every now and then. What deserves a reaction is a series that does not return, not a single poor morning."),
    ("Can Nightly Recharge tell me I am chronically stressed?",
     "Polar says it cannot, in the Limitations section of its own white paper. Because every night is compared with your usual level from the past 28 days, a baseline built during a stressful period is itself unusual, and chronic stress stays hidden inside it. Polar also gives the way out: the usual level updates continuously, so it starts reflecting your normal situation once you have been better for a couple of weeks."),
    ("Nightly Recharge and Recovery Pro disagreed about the same morning. Which is right?",
     "Both measured what they measure. Polar explains the mechanism rather than picking a winner: the two share a foundation and the same RMSSD metric but measure it under different conditions and mix it with different metrics. In Nightly Recharge, lower heart rate and higher variability mean better recovery. In Recovery Pro, recovery counts as incomplete when variability falls either below or above your normal range, because studies have reported both increases and decreases during extremely strenuous training loads."),
    ("Will Nightly Recharge reach FIZKULT.AI?",
     "The status does not travel through either of Polar's published export lists, so the question is really about the direct connection. Polar in our product sits behind an allowlist: both the drawing of the button and the handling of the tap ask the same list of Telegram IDs, which the owner maintains, and an empty list admits nobody. Opening the provider to everyone is a recorded decision, not a request process, and whether the door is open for you is shown in the bot on the Watch and data screen. What Polar Flow does export to Health Connect and Apple Health is workouts, workout heart rate, steps and sleep - not Nightly Recharge, not ANS charge, not the sleep score."),
  ],
  "sources": 'Everything said here about Polar comes from Polar\'s own published documents, each opened and read in full on <b>29 December 2026</b>. A note on method: <span class="mono">support.polar.com</span> and <span class="mono">polar.com</span> answer 200 to any address at all - a control request to <span class="mono">/en/zzz-does-not-exist-control-probe</span> returned 200 with a page titled "Page not found 404", and an invented PDF path under the whitepapers directory returned 200 carrying HTML. Every source below is therefore confirmed by title and body, not by status code. <b>Polar Nightly Recharge white paper</b>, Polar Research and Technology, dated 30 September 2019, 8 pages, verified as a real PDF and parsed (<a href="https://www.polar.com/img/static/whitepapers/pdf/polar-nightly-recharge-white-paper.pdf">polar.com/img/static/whitepapers/pdf/polar-nightly-recharge-white-paper.pdf</a>) - every quotation on this page not attributed elsewhere, including the four-hour window starting thirty minutes after falling asleep, the usual band of minus two to plus two with outliers excluded, the RMSSD range of 20 to 150 ms, the sleep charge band of plus or minus roughly three units, the rule that ANS charge outranks sleep charge with its worked yellow and red examples, the factor list, the Validity and Limitations sections, and the Sleep Plus Stages validation described as unpublished. <b>"Nightly Recharge recovery measurement"</b> (<a href="https://support.polar.com/en/nightly-recharge-recovery-measurement">support.polar.com/en/nightly-recharge-recovery-measurement</a>) - the two-component definition, the 28-day comparison, the scales, the conditions for receiving a status, the heart rate and breathing rate ranges, and the troubleshooting list. <b>"Nightly Recharge FAQs"</b> (<a href="https://support.polar.com/en/nightly-recharge-faqs">support.polar.com/en/nightly-recharge-faqs</a>) - three nights before feedback, breathing rate from the wrist, the night-time-only setting, and the answers on aiming for green, on fitness level and on the sleep tip. <b>"Recovery Pro or Nightly Recharge - which is the right one for me?"</b> (<a href="https://support.polar.com/us-en/recovery-pro-or-nightly-recharge-which-is-the-right-one-for-me">support.polar.com/us-en/recovery-pro-or-nightly-recharge-which-is-the-right-one-for-me</a>) - the shared RMSSD foundation and the admission that the two features can disagree. <b>"Connecting Polar Flow app to Health Connect"</b> (<a href="https://support.polar.com/en/flow-app-health-connect">support.polar.com/en/flow-app-health-connect</a>) and <b>"Connecting Polar Flow with Apple Health"</b> (<a href="https://support.polar.com/en/support/connecting_polar_flow_with_apple_health">support.polar.com/en/support/connecting_polar_flow_with_apple_health</a>) - both export lists, the "physical settings" marking, continuous heart rate not synced, the one-way Apple exchange, and the Data Sources and Access steps. Our own inferences are marked "our read" and are not Polar\'s work. Everything about FIZKULT.AI is <b>checked against the product code on 29 December 2026</b>, branch <span class="mono">origin/main</span> at <span class="mono">c9b03487c</span>: Polar in the gated connection group and the allowlist rule, one decision governing both the drawing of the button and the handling of the tap, the empty list as a working "door shut" state, the per-provider pause switch, the open doors for Garmin, Zwift, Google Health and Apple HealthKit, the connection-screen warning about absent workout history, the sleep fields read from a night, the five readiness components and weights, the floor of two components, the code-level bar on putting a provider\'s sleep score inside our number, the sixty-day lagged median baseline, the maturity floors of fourteen and twenty-one nights, the refusal to average one night across two devices, and the tier split between measurements and judgements including the stripping of baselines from "My data". The live Google Health check of 3 December 2026 and the unrun state of the Polar Flow chain come from our own route matrix at the same commit. Prices are per the <a href="/en/pricing">pricing page</a> on the same date. <span class="note">FIZKULT.AI is an independent service. Polar, Garmin, WHOOP, Apple and Google are marks of their respective owners; we are neither affiliated with nor endorsed by them.</span>',
  "cta_h2": "A morning number of our own - and the parts it is made of, named",
  "cta_body": '<p>Seven days of full Pro. The Morning arrives every day: sleep, recovery with a readiness score out of 100, the week\'s sessions and yesterday - and your personal baseline printed beside the numbers, "usually this much, baseline over this many days". Readiness is built from five components with published weights, each measured against your own baseline rather than an age table; when one has dropped much further than the rest, that one is named in words. The breakdown in full sentences arrives as a second message, behind a button.</p>',
  "start": "site_en_polar_nightly_recharge",
  "back_extra": ' &middot; <a href="/en/polar-fitness-test">Polar Fitness Test and OwnIndex</a> &middot; <a href="/en/polar-orthostatic-test">Polar Orthostatic Test and Recovery Pro</a> &middot; <a href="/en/polar-running-index">Running Index</a> &middot; <a href="/en/polar-sleep-score">Polar sleep score</a> · <a href="/en/garmin/body-battery">Body Battery</a> · <a href="/en/garmin/hrv-status">HRV Status</a> · <a href="/en/garmin/sleep-score">Sleep Score</a>',
}
