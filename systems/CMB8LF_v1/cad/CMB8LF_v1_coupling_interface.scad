// ============================================================
// CMB8LF v1 — coupling_interface.scad
// Bistable Magnetic Coupling — identical at all 9 points
// NdFeB N52 permanent magnet + release coil
// Si₃N₄ ceramic ball bearing · MoS₂ coating
// CC BY-NC 4.0 · Chrystal Moon Base · 2026
// ============================================================

include <CMB8LF_v1_vacuum_config.scad>

// Components:
// RENDER_PART = "body_side"   — body side coupling
//               "leg_side"    — leg side coupling
//               "guide_cone"  — geleidingsneus
//               "pogo_holder" — pogo pin holder
//               "full_assembly" — complete view

RENDER_PART = "full_assembly";

// ── BODY SIDE (fixed to the body) ───────────────────────
module coupling_body_side() {
    difference() {
        union() {
            // Outer ring
            cylinder(d=COUPLING_DIA, h=COUPLING_H);
            // Flange for attachment to body
            translate([0, 0, COUPLING_H - 4])
            cylinder(d=COUPLING_DIA + 10, h=4);
        }
        // Magnet ring recess
        translate([0, 0, 8])
        difference() {
            cylinder(d=COUPLING_DIA - 2, h=10);
            cylinder(d=COUPLING_DIA - 14, h=11);
        }
        // Coil recess (release coil)
        translate([0, 0, 3])
        difference() {
            cylinder(d=COUPLING_DIA - 2, h=6);
            cylinder(d=COUPLING_DIA - 14, h=7);
        }
        // Pogo pin holes (5 pieces, ring spacing)
        for (i = [0:POGO_N-1])
        rotate([0, 0, i * 360/POGO_N])
        translate([POGO_RING_DIA/2, 0, 0])
        cylinder(d=2.5, h=COUPLING_H + 1);
        // Keyway (orientation slot)
        translate([COUPLING_DIA/2 - 4, -3, -1])
        cube([5, 6, COUPLING_H + 2]);
        // Bearing recess
        translate([0, 0, COUPLING_H - 8])
        difference() {
            cylinder(d=32, h=9);
            cylinder(d=22, h=9);
        }
    }
}

// ── LEG SIDE (fixed on leg) ───────────────────────
module coupling_leg_side() {
    difference() {
        union() {
            // Hoofdlichaam
            cylinder(d=COUPLING_DIA - 2, h=COUPLING_H - 2);
            // Flange for attachment to segment
            cylinder(d=COUPLING_DIA + 6, h=4);
        }
        // Geleidingsneus opening
        translate([0, 0, COUPLING_H - 8])
        cylinder(d=30, h=10);
        // Pogo pin kontakten (veergeladen)
        for (i = [0:POGO_N-1])
        rotate([0, 0, i * 360/POGO_N])
        translate([POGO_RING_DIA/2, 0, COUPLING_H - 6])
        cylinder(d=3.5, h=8);
        // Keyway nok
        translate([COUPLING_DIA/2 - 5, -2.5, COUPLING_H - 10])
        cube([3, 5, 12]);
        // Magnet recess
        translate([0, 0, 5])
        difference() {
            cylinder(d=COUPLING_DIA - 3, h=8);
            cylinder(d=COUPLING_DIA - 15, h=9);
        }
    }
}

// ── GELEIDINGSNEUS ───────────────────────────────────────────
module guide_cone() {
    // Conical nose for automatic alignment
    // 30° angle — clears itself when presented
    difference() {
        union() {
            cylinder(d1=28, d2=8, h=20);  // kegel
            translate([0, 0, 20])
            cylinder(d=8, h=5);           // stift
        }
        cylinder(d=6, h=26);  // cable channel through the middle
    }
}

// ── POGO PIN HOLDER ──────────────────────────────────────────
module pogo_holder() {
    // Holder for 5 pogo pins in ring layout
    difference() {
        cylinder(d=POGO_RING_DIA + 8, h=12);
        cylinder(d=POGO_RING_DIA - 8, h=13);
        for (i = [0:POGO_N-1])
        rotate([0, 0, i * 360/POGO_N])
        translate([POGO_RING_DIA/2, 0, -1]) {
            cylinder(d=2.2, h=14);   // pogo pin passage
            cylinder(d=4, h=5);      // countersunk head
        }
        // Keyway position marking
        translate([POGO_RING_DIA/2 + 2, -1.5, -1])
        cube([4, 3, 14]);
    }
    // Label pins (notch per pin)
    for (i = [0:POGO_N-1])
    rotate([0, 0, i * 360/POGO_N])
    translate([POGO_RING_DIA/2 + 5, 0, 10])
    sphere(d=1.5);
}

// ── FULL ASSEMBLY (view) ────────────────────────────
module full_assembly() {
    // Body side (grey)
    color("DimGray") coupling_body_side();
    // Leg side (darker)
    color("SlateGray", 0.8)
    translate([0, 0, COUPLING_H + 2])
    rotate([180, 0, 0])
    coupling_leg_side();
    // Geleidingsneus
    color("LightGray")
    translate([0, 0, COUPLING_H + 2])
    guide_cone();
}

// ── RENDER ───────────────────────────────────────────────────
if (RENDER_PART == "body_side")      coupling_body_side();
else if (RENDER_PART == "leg_side")  coupling_leg_side();
else if (RENDER_PART == "guide_cone") guide_cone();
else if (RENDER_PART == "pogo_holder") pogo_holder();
else full_assembly();
