# Open Points to Think About — CMB

Working document. Ten points to think about, with Berechja's own considerations
where already decided. Not everything needs to be solved — naming it honestly is enough.

---

## 1. Mast and bloom deployment — the two hard mission-enders

**Status: thought through, deliberately accepted.**

- Every robot has **at least 25 fully charged batteries** at departure. The bots are
  only activated once the Pod works. A *temporary* mast interruption is therefore not
  immediately fatal — the fleet can bridge it on its own batteries.
- There are two real "hard" failure points, not one:
  1. **Mast does not unfold / fails structurally** → no power beaming. (Highest-priority
     engineering challenge, already named as such.)
  2. **Pod arrives intact but the bloom does not open** → the robots are locked in,
     can never be activated and cannot solve the problem themselves. No recovery path.
     This is at least as critical as the mast, possibly more critical.
- **What happens in case of total failure is deliberately NOT filled in.** Whether a
  failed mission is rescued (crewed rescue mission, or a 2nd Pod from own revenue)
  depends on data that does not exist yet: the partners' value trade-off and the income
  achieved by then. It is therefore deliberately marked "stop / end" instead of writing a
  fantasy scenario. Honest non-filling, the same discipline as the build time.

> To do (optional): state the 25-battery buffer explicitly in the mast failure analysis,
> and put bloom deployment next to the mast as the second hard mission-ender.

---

## 2. Food/drink before the farm — designed away through sequencing

**Status: solved by design choice.**

- **People only come when EVERYTHING is already running** (robots build and operate
  everything autonomously; the farm runs and is proven before the first human arrives).
  The shaky "start-up period with people present" therefore does not exist — the crew
  arrives in a working house, not a building site. The same gated-growth logic, applied
  to human presence itself.
- **Residents bring their own food/water buffer** as a safety net for "in case something
  is not in order after all". Farm = main food supply; the supply brought along =
  emergency buffer.

Open sub-questions (not urgent):
- How strict is "ready"? One successful harvest or several? Must a full supply buffer be
  ON the base before arrival, so that a failed harvest after arrival is also covered?
  (Ties in with the "minimum complete and proven" question in the build order.)
- Automation must also keep the farm RUNNING autonomously for months and detect a
  failing harvest by itself before a human would see it (link to point 3).

---

## 3. Sinter quality control — threshold earned on Earth, not invented

**Status: method clear, calibration is the work.**

- **Everything is tested on Earth first, in vacuum chambers.** During those tests two
  things are measured at the same time: (a) the actual strength of each test piece
  (physical load test), and (b) what the sensors saw meanwhile (spectroscopy,
  temperature, laser feedback). That coupling yields the **sensor signature of a good
  sinter**.
- On the Moon no physical break test per wall is then needed: the robot measures in real
  time with the same sensors and compares against the threshold learned on Earth.
  **If it does not reach the threshold → rejected. If it reaches the threshold or
  better → only then continue.**
- This is gated growth applied to the yardstick itself: not only proving THAT sintering
  works, but also calibrating HOW you know it works. An empirical calibration line
  instead of an assumption.

To keep in focus:
- **Simulant problem:** calibration is done on highland anorthite *simulant*, not on real
  Peary regolith. Consider accepting the first lunar sintering tasks more conservatively
  (higher threshold) until real material turns out to behave like the simulant.
- **The threshold must catch the weakest spot, not the average.** Load tests on Earth
  must also measure WHERE and HOW it fails, so that the sensor signature recognizes local
  weakness (void, poor layer adhesion) — not only overall quality.

### 3b. Addition — the Earth team supervises (autonomous ≠ unmanned)

- **All data is stored and sent to Earth.** Automated does NOT mean Earth sits back: a
  team continuously reviews the incoming data. As soon as something is "not good/enough",
  the team can **send an update**.
- This solves the threshold weakness of point 3: the acceptance calibration line is NOT
  fixed at departure. If real Peary regolith deviates from the simulant, the team sees
  that in the data and corrects the threshold via an update. Self-correcting supervision.
- **Clear division of tasks:**
  - *Local/autonomous* = everything that must be fast (real-time sinter check, leg
    reflex, collision avoidance). Earth delay is unusable → the robot decides itself.
  - *Earth team* = everything that requires judgement/adjustment (revising thresholds,
    pushing updates, recognizing patterns). A delay of seconds is irrelevant here.
- **Communication delay — honest number:** physical round trip ~2.6 s (~1.3 s one way,
  verified in the repo). In practice expect MORE because of processing, DSN/relay and
  review time — "±4 s" is a reasonable cautious practical estimate for the technical
  round trip. For supervision and adjustment (timescale of minutes to hours) those
  seconds do not matter; they only count for direct control, and that is deliberately
  NOT done (that is what local autonomy is for).

---

## 4. Spare parts — in the garages, quantity set by mass margin

**Status: direction determined, exact calculation for specialists.**

- **Spare parts are kept in the garages at the back** (the 8 garages serve double duty:
  robot shelter + parts storage — existing space, no separate storage module).
- **How many** depends on the **weight margin at launch**. No kilogram figure invented:
  the determining factor (mass margin) is named, filling it in is for the launch
  professionals with real rocket/pod data. The same discipline as build time and cost.

A useful boundary condition to hand over to that calculation:
- The weight margin forces a **prioritization** — not just "how many kg", but "which ones".
- Split: **"dumb" mechanical stuff** (sintered housings, structural parts) may in time be
  made from ISRU; **"smart" electronic stuff** (moteus motors, Jetson brains, lasers,
  electronics) you never make from regolith.
- Rule: **give priority to what is irreplaceable on site** (the smart parts). The fleet
  is ultimately as durable as the critical part you cannot reproduce. Aim the reserve
  stock mainly at those irreplaceable parts.

### 4b. Correction — no electronics swap; the swarm IS the redundancy

**Important insight that adjusts 4.**

- **Swapping electronic components is not realistic.** A robot can couple a ready-made
  **leg or head** (complete module), but cannot replace loose internal electronics — too
  fine for grippers in dust/vacuum. So: **if the electrical part breaks → end of the
  road for that robot.** No repair at component level.
- **This is precisely the reason to send swarms instead of a few.** Redundancy is not IN
  the robot (repairability) but IN the number (replaceability by a fellow robot). One
  dead sinter robot = a small part of the capacity gone, the rest continues unchanged.
  The electronics repair problem is not solved but **designed away** — made irrelevant
  by quantity.
- **Corrects 4:** no loose electronic spare parts to build in. Reserve = at most
  **complete modules** (whole leg, whole head, ready to couple) and ultimately **more
  whole robots**. The reserve question shifts from "components" to "modules + complete
  robots".

Open follow-up question (see point 6): if a robot dies from dead electronics but its
mechanical parts are still good — can its legs/head be harvested as reserve modules? Then
a dead robot itself becomes a parts source.

### 4c. Dead robot = harvestable parts stock

**Closes the circle — reinforces 4 and 4b.**

- If a robot dies from broken electronics, its **mechanical modules are often still
  fine** (legs and the two front arm-legs with their laser in the palm). Because those
  can be coupled ready-made via EPM (see 4b), they can be removed and serve as a
  **reserve for another robot**. Dead robot = own parts depot. *(Updated 2026-07-20:
  sensors have been permanently integrated in the body since the headless choice — see
  `OPEN-DESIGN-INQUIRY-robot-head.md` — and are therefore not harvestable as a loose
  part. Legs and arm-legs remain harvestable.)*
- **No new tooling needed:** the Watchers can already decouple legs/arm-legs. Harvesting
  a carcass is mechanically the same action as a repair. The system can already do this —
  it only needs to be recognized as a protocol.
- **Reduces the stock brought along further:** the fleet generates its own reserve
  modules as robots die. The swarm cannibalizes its dead to keep going longer — a
  self-sufficient cycle.

Nuance (assessment by the Earth team, see 3b):
- Not every dead robot yields usable modules. Dead electronics → legs mostly good.
  Crash/fall/structural damage → mechanical parts possibly bent → little to harvest.
- Wear: a leg with many walking hours in dust is "working" but worn — whether or not to
  reuse it is a data judgement ("walked X hours, still good enough, yes/no").

---

## 5. Fast reaction vs Earth delay — maglev reasoned away twice

**Status: not an issue, for two reasons.**

- **One pod per track, never several** (several per track cannot be realized
  technically). No second pod = no collision = no split-second collision avoidance
  needed. Problem designed away by removing the cause (the same pattern as farm
  sequencing and swarm-instead-of-repair).
- **By the time maglev transport is needed, there are people.** Maglev belongs to the
  built-out base/"city" (later phase), not to the unmanned Earth-dependent phase. Local
  human supervision has no Earth delay. The slow link (Earth) has by then already been
  replaced by people on site.
- The consistency check therefore comes out favorable: the fast transport only arrives
  once the slow link is gone. No hidden place where something fast waits on Earth.

For later (consequence, not a problem): more transport = more **tracks**, not more pods
per track. The scaling question shifts to "how many tracks" (expensive: digging +
sintering + maglev coil). For the capacity calculation by the professionals.

> General principle confirmed: fast = local/autonomous, slow judgement = Earth (or
> later: local people). Applies to robots (gait, sinter check), emergencies, and
> transport.

---

## 6. Dead hull (after harvesting) — execution detail, not vision

**Status: deliberately left to professionals.**

- After harvesting usable modules (4c), a hull remains (dead body + electronics). Over
  the years these pile up.
- **Options exist and are scalable** (leave in place / graveyard / recycle as raw
  material via the existing metal recycling in waste processing) — but which option,
  when and how much is an **operational optimization** that depends on energy costs,
  material yield, work-area pressure and what the robots have better to do at that
  moment. That is an engineering/operations decision with data, not a vision question.
- **Principle (applies more broadly):** the vision, principles and architecture belong
  to the visionary; the "exactly how many / which method / which threshold" is for the
  professionals. The same discipline as with build time, cost, robot count and spare
  parts. Honestly guarding the boundary of one's own role = credibility with those
  professionals.

---

## 7. Dust while working — mitigated by "sintering in front of the feet"

**Status: exposure much lower than assumed.**

- The robots **sinter in front of their feet starting from the Pod**: as they go they
  make a sintered, dust-bound surface under themselves. They do NOT plod through loose
  dust 24/7 — they move largely over their own sintered paths. Bound regolith does not
  raise dust; a sintered surface gives no loose sharp particles.
- **Elegant side effect:** sintering not only solves the construction problem, but also
  creates its own clean working environment. The dust-free area grows along with the
  base.
- The existing mitigation (Si₃N₄ ceramic bearings + MoS₂ dry lubrication) therefore does
  not have to fight a constant dust storm, but a manageable, localized exposure.

Nuances to keep in focus (Earth / vacuum chamber test phase):
- **The edge zone stays dusty:** on the boundary "sintered ↔ loose dust" they DO work in
  the loose material (that is where the sintering happens). Exposure is not zero but
  **concentrated at the work boundary** — especially the legs/palm closest to fresh
  sintered work. Wear is localized, not everywhere.
- **Sintering can itself throw up dust:** laser → melt → possibly detached/ejected
  particles (thermal shock, outgassing). Test question for the vacuum chamber: does
  freshly sintered material behave neatly, or is fine material released that creeps into
  the palm mechanisms?

---

## 8. View of Earth from Peary — strong idea, verify the percentage

**Status: verified, with nuance.**

- Your memory was right: Peary lies on the northern limb of the Moon, seen from the side
  from Earth → Earth stands **low on the horizon but visible**. The 4 "peaks of eternal
  light" (the same high, isolated peaks that catch sunlight) have the best chance of a
  clear line of sight to the low-standing Earth. Your reasoning "not from the crater but
  from the peaks, and one peak is enough because everything is connected" is logical and
  largely correct.
- **Nuance — no guaranteed 100% permanent line of sight:**
  - "Eternal light" is seasonal (not truly eternal light; winter data is missing);
    libration sometimes puts Earth higher/lower → at the lowest moments the view from a
    specific point can drop out.
  - Professionals measure the **percentage of time** Earth is visible. Compare the south
    pole: ~50% visibility from the Shackleton rim was deemed too low → Malapert Massif
    (93%) proposed as a relay location.
- **To verify with real topographic data (LOLA):**
  1. What % of the time does at least one of the 4 peaks have a clear view of Earth?
  2. If < ~100%: do you accept communication gaps, or lean on a **relay satellite**
     (Lunar Gateway / lunar relay network — infrastructure that is NOT yours)?
- **Mitigating:** CMB mostly sends data in batches (no real-time control — that is
  local, see 3b and 5). Short communication gaps are then acceptable: store data and send
  it as soon as there is visibility again. A continuous link is a bonus, not a hard
  requirement.

---

## 9. Dependence on Peary ice — stronger than thought, with honest nuance

**Status: safety net built in via timing; ice existence solid, extractability uncertain.**

- **Biggest safety net = timing.** Water is not needed for most of the construction, and
  it takes years before the first human comes. So the ice assumption only has to be true
  at human arrival — and those years provide time for targeted ISRU prospecting that
  REALLY measures the ice before a life depends on it. Verify instead of gamble (gated
  growth).
- **Evidence that there IS ice at the north pole is solid and multiple** (supplied by
  Berechja, consistent with repo sources):
  - M3 / Chandrayaan-1 (Li et al. 2018) — direct IR evidence of surface water ice.
    (Already in repo.)
  - LCROSS (Colaprete et al. 2010) — impact plume showed water ice. (Already in repo.)
  - LRO / LEND neutron detection — elevated hydrogen above Peary PSRs.
  - Chandrayaan-2 DFSAR radar — polarization consistent with subsurface ice, meters deep.
- **Honest nuance — "present" ≠ "extractable at my site":**
  1. Measurements concern the **PSR crater floors** (always shadow). The base stands on
     the **illuminated rim**. Ice sits in the dark pit, possibly km from the work site →
     extraction is a logistics problem in itself.
  2. Concentration/extractability uncertain: it may be finely mixed with regolith at a
     low %, "stuck meters deep" = harder to dig. An elevated H signal ≠ a thick layer of
     pure ice.
  3. LEND neutron data has been partly disputed scientifically.
- **Plan B is built in:** if prospecting disappoints, it is known years in advance →
  adjust without lives at stake: MRE oxygen for breathing air (no water needed), thicker
  regolith instead of a water layer for shielding, bring along/recycle more water for
  drinking water + hydrogen fuel. What is uncertain is not "whether there is ice" but
  "how much, how deep, how pure, how far" — exactly what prospecting answers.

---

## 10. The critical foundation: a WORKING swarm — otherwise nothing works

**Status: THE core priority, sharper than a chain of steps.**

- Not "Pod lands → bloom → mast → sinter" as a loose chain — those steps are all
  **delivery mechanisms for the swarm**. Pod, bloom, mast exist only to get the robots on
  the ground and supplied with power. A perfectly landed Pod with unfolded mast is
  **useless if the swarm does not function**.
- The real foundation is not an event but a **capability**: does the swarm work? Can the
  robots walk / sinter / cooperate / sustain themselves autonomously, together,
  reliably? Everything (base, ISRU, farm, people) is a consequence that only exists once
  that is true.
- **Consistent with the whole line of thought:** the swarm was the answer every time — no
  electronics repair needed (4b), one dead robot no disaster (4c), supplies its own
  spare parts (4c), sinters its own clean path (7). The swarm is the heart; the rest is
  support or consequence.
- **Practical consequence (confirms the current focus):** the prototype (CMB8LF
  Prototype), gait logic, Jetson for local seeing-and-thinking, testing sintering in
  vacuum chambers — that IS work on the swarm capability. The limited time/money is
  already on the most critical point. Good instinct.
- **Phase-0 gate, clear criterion:** not "once the Pod is designed" but **"once it has
  been proven on Earth that a swarm of these robots can walk, sinter, cooperate and
  sustain itself autonomously."** If that does not succeed → no launch makes sense. If it
  does succeed → the rest is a matter of getting it to the Moon.

### 8b. Satellites around the Moon — relay solves the line-of-sight gap (ESA Moonlight)

**Good news, partly already operational.**

- Satellites ARE COMING around the Moon. ESA's **Moonlight programme**: a constellation
  of 5 lunar satellites (1 communication + 4 navigation), data network up to 400,000 km.
  The first — **Lunar Pathfinder** — operational 2026; full system ~2030.
- **Solves point 8:** instead of hoping for a clear line of sight from the peaks, you
  send data to a relay satellite that passes it on when IT has a view of Earth. It
  catches the line-of-sight gaps. Intended precisely for polar/far-side missions that
  would otherwise have to bring their own relay. It is a **service** (becoming a
  customer), not an own build.
- **Two caveats:**
  1. Moonlight currently prioritizes the **south pole** (Artemis). Peary = north pole.
     Find out whether and when there is north-pole coverage — a concrete question for ESA
     (OSIP entry).
  2. It is an **external dependency** (ESA/Telespazio network + their coverage choices).
- **Smartest setup = combination:** own direct peak link as an independent basis +
  Moonlight as a relay to close gaps once north-pole coverage exists. Two independent
  routes to Earth > leaning on one.
