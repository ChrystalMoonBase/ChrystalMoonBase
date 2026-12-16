// ============================================================
// CMB8LF v1 — AMBIENT LIGHTING SYSTEM
// Soft red glow · ROG Strix breathing effect
// All zones on one WS2812B data chain · Pico W #1 GP14
// ============================================================
// ZONES:
//   Zone 1: Eyes (2x WS2812B) — already planned in head module
//   Zone 2: Leg armor vents (8 legs × 3 LEDs = 24)
//   Zone 3: Body underside ring (12 LEDs)
//   Zone 4: Neck ring head-body (8 LEDs)
//   Zone 5: Heupgewrichten (8 × 1 LED = 8 LEDs)
//   TOTAL: ~54 WS2812B on one chain
//
// EFFECT: ROG Strix breathing
//   Base:  3% brightness (never fully off)
//   Puls:  4-6 second period
//   Peak:  18% brightness
//   Color: RGB(180, 0, 0) — deep red, not orange
//   Never: blue · green · white in ambient mode
// ============================================================

$fn = 36;

// ── Material ─────────────────────────────────────────────────
// DIFFUSER PANELS: PEBA Shore 85 (translucent natural)
//   → print in natural/white PEBA · backlit red = warm glow
//   → no frosted spray needed · PEBA diffuses naturally
// LED mounts/channels: Prusament PC Space Grade Black

// ── PARAMETERS ────────────────────────────────────────────────
wall         = 5.0;
armor_wall   = 2.5;
thermal_gap  = 1.2;
tol_fit      = 0.2;
tol_snap     = 0.15;

// WS2812B LED dimensions
led_w        = 5.0;   // 5x5mm package
led_h        = 1.6;   // PCB thickness
led_pitch    = 10.0;  // center-to-center op strip
led_strip_w  = 8.0;   // strip width (8mm)
led_strip_h  = 2.0;   // strip thickness incl. LEDs

// Diffuser panel
diff_t       = 1.5;   // thickness of PEBA diffuser
diff_gap     = 2.0;   // air gap LED → diffuser (spread)

// ── LEG ARMOR VENT DIFFUSER ──────────────────────────────────
// Fits behind the existing ventilation slots in femur/tibia armor
// Replaces the rear part of the armor panel

module leg_vent_diffuser(vent_count=4, spacing=14, vent_w_slot=1.8) {
    // Translucent PEBA panel · print in natural PEBA Shore 85
    // Press in from the inside of the armor · click onto tab
    panel_w = (vent_count - 1) * spacing + vent_w_slot * 4;
    panel_h = 20.0;

    difference() {
        // Diffuser body
        union() {
            cube([panel_w, diff_t, panel_h], center=true);
            // Snap tabs for fitting into armor
            for(side=[-1,1])
                translate([side*(panel_w/2-3), diff_t/2, 0])
                    cube([4, 1.5, panel_h-4], center=true);
        }
        // Vent alignment (slots match armor)
        for(i=[0:vent_count-1])
            translate([i*spacing - (vent_count-1)*spacing/2,
                       0, 0])
                cube([vent_w_slot+0.5, diff_t+1, panel_h-4],
                     center=true);
    }
}

module leg_led_channel(led_count=3) {
    // LED strip channel behind diffuser · in armor inner wall
    // Print in PC Space Grade · diffuser apart in PEBA
    channel_l = (led_count-1) * led_pitch + led_strip_w + 4;

    difference() {
        cube([channel_l, led_strip_w+4, led_strip_h+diff_gap+diff_t+2],
             center=true);
        // LED strip recess
        translate([0, 0, -diff_gap/2])
            cube([channel_l-2, led_strip_w+tol_fit*2,
                  led_strip_h+tol_fit*2], center=true);
        // Diffuser groove
        translate([0, 0, led_strip_h/2+diff_gap])
            cube([channel_l+1, led_strip_w+2, diff_t+tol_fit*2],
                 center=true);
        // Kabeluitgang
        translate([channel_l/2-3, 0, -led_strip_h])
            cube([6, 4, led_strip_h*3], center=true);
    }
}

// ── NEKRING ───────────────────────────────────────────────────
// Between head and body · 8 WS2812B · circumferential
// Mounts on the neck tube (42mm diameter)

module neck_led_ring() {
    neck_d     = 42.0;
    ring_od    = neck_d + 24.0;
    ring_id    = neck_d + tol_fit*2;
    ring_h     = 8.0;
    led_count  = 8;

    difference() {
        union() {
            // Ring body
            cylinder(d=ring_od, h=ring_h);
            // Flange for mounting
            translate([0,0,-2])
                cylinder(d=ring_od+4, h=2);
        }
        // Neck tube pass-through
        cylinder(d=ring_id, h=ring_h+1);
        // LED pockets (8 around, facing outward)
        for(i=[0:led_count-1])
            rotate([0,0,i*(360/led_count)])
                translate([neck_d/2+8, 0, ring_h/2])
                    cube([led_strip_w+tol_fit*2,
                          led_strip_h+tol_fit*2,
                          led_strip_w+2], center=true);
        // Diffuser groove, outside (PEBA ring)
        cylinder(d=ring_od+0.5, h=diff_t, center=false);
        translate([0,0,diff_t])
            cylinder(d1=ring_od+0.5, d2=ring_od-3,
                     h=ring_h-diff_t);
        // Kabelgoot
        translate([0, neck_d/2+2, ring_h/2])
            cube([4, 8, ring_h], center=true);
        // M2 mounting bolts (4×)
        for(ang=[45,135,225,315])
            rotate([0,0,ang])
                translate([ring_od/2-4, 0, 0])
                    cylinder(d=2.4, h=ring_h+1);
    }
}

// ── NEKRING DIFFUSER ──────────────────────────────────────────
// Translucent PEBA ring · fits over neck_led_ring outside

module neck_diffuser_ring() {
    neck_d  = 42.0;
    ring_od = neck_d + 24.0;

    difference() {
        cylinder(d=ring_od+diff_t*2+0.5, h=6);
        cylinder(d=ring_od-tol_snap*2, h=7);
    }
}

// ── HIP GLOW INSERT ──────────────────────────────────────────
// Small LED insert in hip armor · 1 WS2812B per hip
// Fits in existing ventilation slot of hip joint

module hip_led_insert() {
    insert_w = 12.0;
    insert_d = led_strip_h + diff_gap + diff_t + 2;
    insert_h = 12.0;

    difference() {
        cube([insert_w, insert_d, insert_h], center=true);
        // LED recess
        translate([0, -insert_d/2+led_strip_h/2+0.5, 0])
            cube([led_w+tol_fit*2, led_strip_h+tol_fit,
                  led_w+tol_fit*2], center=true);
        // Diffuser slot
        translate([0, insert_d/2-diff_t/2, 0])
            cube([insert_w-1, diff_t+tol_fit, insert_h-1],
                 center=true);
        // Kabelgoot
        translate([0, 0, -insert_h/2])
            cube([4, insert_d+1, 4], center=true);
    }
}

// ── BODY BELLY STRIP CHANNEL ────────────────────────────────────
// Ring of 12 LEDs on body underside · shines downward
// Mounts in the bottom plate of the chassis

module body_belly_channel(led_count=12, radius=80) {
    // Circular channel in the body bottom plate
    // Cross-section: led_strip_w × (led_strip_h+diff_gap+diff_t)
    rotate_extrude(angle=360)
        translate([radius, 0, 0])
            difference() {
                square([led_strip_w+6, led_strip_h+diff_gap+diff_t+4],
                       center=true);
                // LED strip recess
                translate([0, -(diff_gap+diff_t)/2])
                    square([led_strip_w+tol_fit*2,
                            led_strip_h+tol_fit*2], center=true);
                // Diffuser slot (underside · facing floor)
                translate([0, (led_strip_h+diff_gap)/2])
                    square([led_strip_w+2, diff_t+tol_fit*2],
                           center=true);
            }
}

module body_belly_diffuser(radius=80) {
    // PEBA diffuser ring · mounts on body underside
    rotate_extrude(angle=360)
        translate([radius, 0, 0])
            square([led_strip_w+2, diff_t], center=true);
}

// ══════════════════════════════════════════════════════════════
// RENDER — choose a zone to view
// ══════════════════════════════════════════════════════════════

ZONE = "all"; // "leg" "neck" "hip" "belly" "all"

if(ZONE == "leg" || ZONE == "all") {
    color("SteelBlue", 0.9)
        translate([0, 0, 0]) leg_led_channel(led_count=3);
    color("WhiteSmoke", 0.7)
        translate([0, led_strip_w/2+diff_gap+diff_t, 0])
            leg_vent_diffuser(vent_count=4);
}

if(ZONE == "neck" || ZONE == "all") {
    translate([80, 0, 0]) {
        color("SteelBlue", 0.9) neck_led_ring();
        color("WhiteSmoke", 0.5) neck_diffuser_ring();
    }
}

if(ZONE == "hip" || ZONE == "all") {
    translate([160, 0, 0])
        color("SteelBlue", 0.9) hip_led_insert();
}

if(ZONE == "belly" || ZONE == "all") {
    translate([0, 0, -30]) {
        color("SteelBlue", 0.6) body_belly_channel();
        color("WhiteSmoke", 0.5)
            translate([0, 0, (led_strip_h+diff_gap)/2])
                body_belly_diffuser();
    }
}

// ============================================================
// PRINT INSTRUCTIONS
// ── LED CHANNELS (SteelBlue) ─────────────────────────────────
//   Material : Prusament PC Space Grade Black
//   Layer     : 0.15mm · 30% gyroid
//   Orientation: channel opening upward
//
// ── DIFFUSER PANELS (WhiteSmoke/translucent) ───────────────
//   Material : PEBA Shore 85 NATURAL (not black!)
//   Layer     : 0.15mm · 20% gyroid
//   Effect    : diffuses WS2812B red into a soft glow
//   Tip       : the thicker the wall, the softer the glow
//
// ── Assembly order ────────────────────────────────────────
//   1. Press the WS2812B strip into the channel
//   2. Route cable to Pico #1 GP14 chain
//   3. Press in the PEBA diffuser (click tabs / friction)
//   4. Close the armor panel
//   NB: no glue · PEBA is serviceable in vacuum
//
// ── FIRMWARE BREATHING EFFECT ───────────────────────────────
//   import board, neopixel, math, time
//
//   pixels = neopixel.NeoPixel(board.GP14, 54)
//
//   BASE  = 0.03   # 3% minimum brightness
//   PEAK  = 0.18   # 18% maximum brightness
//   PERIOD = 5.0   # seconds per breath
//   RED   = (180, 0, 0)  # deep red, not orange
//
//   def breath(t):
//       phase = math.sin(2 * math.pi * t / PERIOD)
//       brightness = BASE + (PEAK - BASE) * (phase + 1) / 2
//       r = int(RED[0] * brightness)
//       pixels.fill((r, 0, 0))
//       pixels.show()
//
//   t = 0
//   while True:
//       breath(t)
//       t += 0.05
//       time.sleep(0.05)
//
// ── ZONES AND LED COUNTS ──────────────────────────────────
//   Zone 1: Eyes (2x WS2812B) ............... index 0-1
//   Zone 2: Leg armor (8x3=24 WS2812B) ..... index 2-25
//   Zone 3: Body underside (12 WS2812B) ..... index 26-37
//   Zone 4: Nekring (8 WS2812B) ............. index 38-45
//   Zone 5: Heupgewrichten (8 WS2812B) ...... index 46-53
//   TOTAL: 54 WS2812B on one GP14 chain
//
//   Zones can be driven individually:
//   pixels[0:2].fill((180,0,0))   # eyes only
//   pixels[38:46].fill((180,0,0)) # neck ring only
// ============================================================
