// ============================================================
// CMB8LF v1 — leg_gripper.scad
// Gripper Leg — Legs 1 + 2 (left + right)
// Identical to standard leg BUT tibia ends in laser palm
// instead of standard footpad
// CC BY-NC 4.0 · Chrystal Moon Base · 2026
// ============================================================
// RENDER_PART:
//   "coxa"         — hip (identical to standard)
//   "femur"        — upper leg (identical to standard)
//   "tibia_arm"    — lower leg for gripper (adapted end)
//   "palm_assembly"— laser palm + 4 fingers
//   "full_arm"     — complete gripper leg preview
// ============================================================

include <CMB8LF_v1_vacuum_config.scad>
include <CMB8LF_v1_leg_standard.scad>  // reuse coxa + femur

RENDER_PART = "full_arm";

// ── TIBIA FOR GRIPPER (adapted end) ──────────────────
// Identical to standard tibia but lowest 25mm
// is an adapter plate for the palm coupling
module tibia_arm() {
    difference() {
        // Same outer shape as the standard tibia
        rounded_box(TIBIA_OUT_W, TIBIA_OUT_D, TIBIA_L, r=3);

        // Hollow core
        translate([0, 0, PEEK_WALL])
        rounded_box(TIBIA_IN_W, TIBIA_IN_D,
                    TIBIA_L - PEEK_WALL + 1, r=2);

        // Coupling top (to femur)
        translate([0, 0, TIBIA_L - COUPLING_H])
        cylinder(d=COUPLING_DIA + 2, h=COUPLING_H + 2);

        // Palm coupling bottom (different from standard foot)
        // Palm uses the SAME bistable coupling
        translate([0, 0, -1])
        cylinder(d=COUPLING_DIA + 2, h=COUPLING_H + 2);

        // Kabelgoot
        translate([TIBIA_OUT_W/2 - 4, 0, PEEK_WALL + 2])
        cube([5, 8, TIBIA_L - PEEK_WALL * 2], center=true);

        // Heat-set inserts
        for (x = [-TIBIA_OUT_W/2 + 6, TIBIA_OUT_W/2 - 6])
        for (y = [-TIBIA_OUT_D/2 + 6, TIBIA_OUT_D/2 - 6]) {
            translate([x, y, 0]) heat_set(3.2, 8);
            translate([x, y, TIBIA_L - 8]) heat_set(3.2, 8);
        }
    }
}

// ── PALM KOPPELINGSADAPTER ────────────────────────────────────
// Connects tibia to AL6061 palm core
// Transfers force + rotates for shield swap
module palm_adapter() {
    difference() {
        cylinder(d=COUPLING_DIA + 8, h=20);
        // Coupling interface top (to tibia)
        cylinder(d=COUPLING_DIA + 2, h=COUPLING_H + 1);
        // Palm attachment bottom (M3 × 4)
        for (a = [0:90:270])
        rotate([0, 0, a])
        translate([PALM_W/3, 0, 15])
        cylinder(d=3.2, h=8);
        // Cable channel through the middle
        cylinder(d=8, h=21);
    }
}

// ── COMPLETE GRIPPER LEG PREVIEW ────────────────────────────
module full_arm() {
    space = 20;

    // TIBIA ARM (lowest leg segment — adapted)
    color("DimGray") tibia_arm();
    color("Wheat", 0.4)
    aerogel_jacket(TIBIA_OUT_W, TIBIA_OUT_D, TIBIA_L);
    color("SlateGray", 0.7)
    shield_with_grips(TIBIA_SH_W, TIBIA_SH_D, TIBIA_L,
                      TIBIA_OUT_W, TIBIA_OUT_D);

    // Palm adapter
    translate([0, 0, -space - 20])
    color("Silver")
    palm_adapter();

    // PALM + GRIPPER (from palm_laser.scad)
    translate([0, 0, -space - 20 - PALM_H])
    color("Silver", 0.9) {
        // Palm core (simplified for preview)
        rounded_box(PALM_W, PALM_D, PALM_H, r=4);
    }

    // FEMUR (upper leg — identical to standard)
    translate([0, 0, TIBIA_L + space]) {
        color("DimGray") femur_bot();
        color("Wheat", 0.4)
        aerogel_jacket(FEMUR_OUT_W, FEMUR_OUT_D, FEMUR_L);
        color("SlateGray", 0.7)
        shield_with_grips(FEMUR_SH_W, FEMUR_SH_D, FEMUR_L,
                          FEMUR_OUT_W, FEMUR_OUT_D);
    }

    // COXA (hip — identical to standard)
    translate([0, 0, TIBIA_L + space + FEMUR_L + space]) {
        color("DimGray") coxa_bot();
        color("Wheat", 0.4)
        aerogel_jacket(COXA_OUT_W, COXA_OUT_D, COXA_L);
        color("SlateGray", 0.7)
        shield_with_grips(COXA_SH_W, COXA_SH_D, COXA_L,
                          COXA_OUT_W, COXA_OUT_D);
    }

    // Laser indicators (red + green)
    translate([0, 0, -space - 20 - PALM_H - 8]) {
        color("Red",       0.8) translate([-LASER_SPACING/2, 0, 0]) cylinder(d=2.5, h=9);
        color("LimeGreen", 0.8) translate([ LASER_SPACING/2, 0, 0]) cylinder(d=2.5, h=9);
    }
}

// ── RENDER ───────────────────────────────────────────────────
if      (RENDER_PART == "coxa")         coxa_bot();
else if (RENDER_PART == "femur")        femur_bot();
else if (RENDER_PART == "tibia_arm")    tibia_arm();
else if (RENDER_PART == "palm_adapter") palm_adapter();
else    full_arm();
