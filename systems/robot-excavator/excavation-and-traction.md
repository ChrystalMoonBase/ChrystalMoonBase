# CMB Excavator — Excavation and traction

**Software only, no guarantee.** Rankine model, our assumptions; see [`software-test/README.md`](software-test/README.md).

## The bottleneck is grip, not power **[E]**

Lunar gravity is 1.62 m/s². Tractive force is limited by friction times weight. Wilkinson and DeGennaro (2007) expect a pull/weight ratio of about 0.21 on the Moon, i.e. about 0.35 N per kg ([arXiv 2205.00839](https://arxiv.org/pdf/2205.00839), quoting them). Tractive force and resistive torque fall by 1/6 from Earth to lunar gravity for the same mass ([Springer, Space Sci Rev](https://link.springer.com/article/10.1007/s11214-025-01164-8)).

For a 1000 kg machine:

| Pull/weight ratio | Max pull | Power at 100 m/h | Energy to push 100 m |
|---|---|---|---|
| 0.21 [V: ratio] | 340 N | 9.5 W | 9.5 Wh |
| 0.5 [W: assumed] | 810 N | 22.5 W | 22.5 Wh |

At 1 m/h the power is below 0.25 W. Energy per distance does not depend on speed. **Speed is free; mass is what buys pushing force.**

## Blade (original option) **[E]**

Fixed polished blade, 1.2 m wide (original: Al-Mg-Sc, 8 mm, see original file). Blade resistance from classical Rankine passive-earth pressure (vertical blade, no wall friction). Reachable depth for a 1.2 m blade, ratio 0.21:

| Machine mass | loose soil | medium | dense |
|---|---|---|---|
| 1000 kg | 25.0 cm | 10.3 cm | 4.7 cm |

Mass needed for 10 cm depth with a 1.2 m blade: 234 / 967 / 2352 kg (loose / medium / dense), ratio 0.21; 98 / 406 / 988 kg at ratio 0.5. Soil parameters are source range ends (friction 30–50°, cohesion 0.1–1 kPa, density 1.30–1.92 g/cm³: [arXiv 2511.08503](https://arxiv.org/pdf/2511.08503), [NTRS 20220018853](https://ntrs.nasa.gov/citations/20220018853)).

Pushing a **heap**: machine mass needed `M = f·m/μ`, with heap friction f. For a 1000 kg heap: f=0.3/0.5/0.8 needs 1429/2381/3810 kg at μ 0.21 and 600/1000/1600 kg at μ 0.5 **[E]**.

## Counter-rotating drums (alternative) **[V]**

NASA's RASSOR uses two counter-rotating bucket drums with near-zero net reaction force, so a light machine can dig in low gravity ([NASA KSC-TOPS-7](https://technology.nasa.gov/patent/KSC-TOPS-7); [NTRS 20130009412](https://ntrs.nasa.gov/citations/20130009412)). RASSOR 2.0: 66 kg, at least 2.7 t of regolith per day ([NTRS 20210011366](https://ntrs.nasa.gov/citations/20210011366)). Its successor IPEx (30 kg class) targets 10,000 kg ([NTRS 20240008162](https://ntrs.nasa.gov/citations/20240008162)). Drums bring rotating parts in the dust, but they are the proven way to avoid needing a heavy machine.

**Keep both.** Per the publishing rule, the blade stays as the original option and the drums are shown as a better-documented alternative. Which is better for a sealed, dust-tolerant, slow machine is **[?]**.

## Arm **[?]**

See the scope question in the README. If an arm stays, it lives inside the body, and the hatch is the biggest dust risk. If the Ferry takes over all material moving and the job is levelling, a blade may be enough.

## Coverage of the 505 m platform **[E]**

505 m is read as a **diameter**: 20.0 ha (as a radius it would be 80.1 ha).

| Strip width | Distance for one full pass | Time at 1 m/h | at 10 m/h | at 100 m/h |
|---|---|---|---|---|
| 0.5 m | 401 km | 45.7 y | 4.6 y | 167 d |
| 1.2 m | 167 km | 19.0 y | 1.9 y | 70 d |
| 2.0 m | 100 km | 11.4 y | 1.1 y | 42 d |

A lunar year has 12.37 lunar days, so 20 years are 247 lunar days **[E]**. Slow is acceptable only if several Excavators share the work (the fleet block has one per eight robots).
