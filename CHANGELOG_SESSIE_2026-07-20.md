# Sessie 2026-07-20 — Robot-familie hernoeming, headless-propagatie, website-sync

## Robot-familie hernoemd (Engels, functioneel, geen CMB-lettercode)

- `systems/robot-bobcat/` → `systems/robot-excavator/` — **CMB Excavator** (dig/doze).
  Document herschreven en samengevoegd met de voorheen op de L1 geplaatste
  `head-bulldozer.md`, `tools/bulldozer-blade.md` en `tools/digger-tool.md`.
- `systems/robot-transport/` → `systems/robot-ferry/` — **CMB Ferry** (hauler, laadt zelf).
- `CMB8LF-B1` (tunnel-mole) → **CMB Auger** in `horizon/HORIZON_ISRU_cable_network.md`,
  `horizon/_werkversie_NL/HORIZON_ISRU_kabelnetwerk.md` en `horizon/README.md`.
- Besluiten vastgelegd: Excavator waarschijnlijk op wielen (stof-zorg bij tracks), hybride
  stroom (onboard + beaming), Excavator laadt niet zelf (Ferry doet dat — "vele handen"),
  sensoren per robot-klasse specifiek (geen hergebruik van octopod-sensoren), comms/
  autonomy-framework wel gedeeld over de hele vloot.
- CMB8LF blijft de naam voor de octopod-familie (S1/L1); Chrystal Moon Base-merknaam blijft
  ongewijzigd.

## Headless-ontwerp volledig doorgevoerd (CMB8LF-L1)

- `head-attachment-mechanism.md` gearchiveerd naar `archive/` met supersessie-notitie
  (bajonet-koppelmechanisme voor het oude wisselbare-hoofd-model bestaat niet meer).
- `head-bulldozer.md`, `tools/bulldozer-blade.md`, `tools/digger-tool.md` verwijderd —
  inhoud samengevoegd in `robot-excavator/README.md`.
- `tools/README.md`: EPM-rack tabel bevat nu alleen nog de sinterlaser en W-Re tip
  (bulldozer/digger zijn geen L1-tools meer).
- `overview.md`: bulldozer-vraag gemarkeerd als opgelost (dedicated robot); alleen de
  zware sinter-nozzle blijft een open engineering-vraag.
- `OPEN-DESIGN-INQUIRY-robot-head.md`: status van "wegen af" naar "adopted, propagated,
  validatie blijft welkom".
- Losse verouderde head-swap verwijzingen bijgewerkt in: top-level `README.md`,
  `OPEN_DENKPUNTEN.md`, `roadmap/phase-0.2-the-pod.md`,
  `systems/ai-and-monitoring/cybersecurity.md`,
  `roadmap/phase-0-earth/demonstrator-3-robot-locomotion.md`.
- Bouwdoel top-level README aangepast: **CMB8LF-S1-HL** (headless) is nu het primaire
  bouwdoel; de originele CMB8LF-S1 (detachable head) blijft gedocumenteerd als eerdere
  parallelle variant.

## Website (`public/index.html`) synchroniseren

- 3 dode links naar `systems/robot-cmb-r1/` gerepareerd → wijzen nu naar
  `systems/robot-cmb8lf-l1/`, `systems/CMB8LF_v1_HL/` en `systems/robot-excavator/`.
- Robot-aantal inconsistentie (8 vs. 16) gecorrigeerd: alle Engelstalige instanties nu
  consistent "sixteen" (2 per garage × 8 garages; hoger aantal mogelijk na verpakkings-
  engineering).
- Verouderde vaste-4-teams-van-4-specialisten beschrijving ("one melter... one
  stabiliser... one bulldozer...") herschreven naar het taak-toewijzingsmodel + losse
  Excavator, in alle Engelstalige duplicaten van de i18n-dictionary (62 regels).

## Bekende openstaande punten (niet in deze sessie meegenomen)

- De niet-Engelse taalversies (28 talen) van de "acht robots" / vaste-teams-tekst zijn
  **niet** meegenomen in deze pass — alleen de Engelse brontekst is bijgewerkt. Dit
  vereist een aparte vertaalslag.
- De ongebruikte i18n-sleutels `pc.r1.blade` / `pc.r1.digger` (in alle taalversies) zijn
  wees geworden nu de knoppen direct naar het Excavator-document linken, maar zijn niet
  opgeruimd.
- De vier robotdocumenten met materiaalkeuzes/bekabeling (L1-materiaalupgrade, Excavator,
  Ferry, Auger) zijn bewust **niet** in deze pass geschreven — die worden in een aparte
  sessie samen uitgewerkt.

## Vervolg — CMB Excavator volledig uitgewerkt (avond-sessie)

- Locomotie definitief: NiTi (Nitinol) superelastische mesh-wielen (NASA Glenn heritage),
  geen tracks, geen schroefaandrijving.
- Mechanisme definitief: blad vast/extern/passief (geen bewegende delen dus geen stof-
  risico), graafarm inklapbaar onder een luik met vaste bak (geen EPM-tool-swap meer nodig
  op deze machine).
- Drie bedrijfsmodi (transit/dozing/digging) vastgelegd als oplossing voor het snelheid-
  versus-kracht compromis van direct-drive elektromotoren.
- Materialen: NiTi wielen, Ti-6Al-4V chassis+arm, Al-Mg-Sc blad, Si3N4/MoS2 lagers,
  ferrofluidic seal op het ene arm-scharnier, polyimide bekabeling — allemaal zonder
  Peary-ISRU-beperking (robots worden op Aarde gebouwd en getest).
- Motor-kandidaten: Exlar/Tolomatic (hydrauliek-vervangende roller-screw actuatoren) voor
  het hoofdscharnier van de arm; CubeMars AK45-36 / MyActuator RMD-X10 V3 (zelfde CAN-bus
  BLDC-familie als de S1's moteus) voor wielnaven en lichtere gewrichten.
- Vermogen: eerste-orde schatting 20-35 kW piek, gebaseerd op vergelijkbare terrestrische
  1-4 ton graafmachines (14-25 kW motoren).
- **Belangrijke koerswijziging:** laser-beaming voor zwaar werk **geschrapt** — round-trip
  efficiëntie (~45% laser-opwekking x ~50-60% GaAs-ontvangst ≈ 25%) zou ~140 kW mast-
  ingangsvermogen vereisen voor 35 kW bruikbaar op de robot, wat vrijwel het hele
  mastbudget (129-177 kW, bedoeld voor de hele 16-robot L1-vloot) zou opeisen. Excavator
  wordt nu **volledig onboard batterij, garage-geladen** (net als de octopods de mast-
  laser exclusief houden omdat zij stilstaand werken). Batterij dient ook als tegengewicht
  tegen de bladreactiekracht.
- Klein passief GaAs-noodpaneel toegevoegd: geen actief-werk-vermogen, alleen bedoeld om
  bij batterijdegradatie of vastlopen op eigen kracht terug naar de garage te kunnen
  kruipen.

## Nog open voor een volgende sessie

- Ferry en Auger documenten nog niet met dezelfde diepgang (materialen/motoren/bekabeling)
  uitgewerkt — alleen Excavator is vandaag compleet gemaakt.
- Exacte motor-count en koppelbudget per gewricht (afhankelijk van arm-geometrie en
  graafkracht-doelen).
