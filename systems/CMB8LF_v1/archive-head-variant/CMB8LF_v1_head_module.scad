// ============================================================
// CMB8LF v1 — head_module.scad
// Head Module — All Sensors · Pan + Tilt
// Position: BETWEEN leg 1 and leg 2 (not on top)
// CC BY-NC 4.0 · Chrystal Moon Base · 2026
// ============================================================

include <CMB8LF_v1_vacuum_config.scad>

RENDER_PART = "full_assembly";

module head_body() {
    difference() {
        rounded_box(HEAD_W, HEAD_D, HEAD_H, r=5);
        // Hollow core
        translate([0, 0, PEEK_WALL])
        rounded_box(HEAD_W - 2*PEEK_WALL,
                    HEAD_D - 2*PEEK_WALL,
                    HEAD_H, r=3);
        // Camera window (front)
        translate([0, -HEAD_D/2 - 1, HEAD_H*0.4])
        rotate([90, 0, 0])
        union() {
            // Pi Camera 3 NoIR
            translate([-12, 0, 0])
            cube([24, 16, 10], center=true);
            // FLIR Lepton 3.5
            translate([18, 0, 0])
            cube([13, 13, 10], center=true);
        }
        // RPLIDAR space (top)
        translate([0, 0, HEAD_H - 12])
        cylinder(d=70, h=14);
        // ToF sensors (sides)
        translate([HEAD_W/2, 0, HEAD_H*0.4])
        rotate([0, 90, 0])
        cylinder(d=8, h=10);
        translate([-HEAD_W/2, 0, HEAD_H*0.4])
        rotate([0, 90, 0])
        cylinder(d=8, h=10);
        // IR LED array holes (6×)
        for (a = [-60:30:60])
        rotate([0, 0, a])
        translate([HEAD_W*0.3, -HEAD_D/2, HEAD_H*0.35])
        cylinder(d=7, h=10);
        // RGB eyes (WS2812B ×2)
        translate([-15, -HEAD_D/2, HEAD_H*0.55])
        cylinder(d=6, h=8);
        translate([15, -HEAD_D/2, HEAD_H*0.55])
        cylinder(d=6, h=8);
        // Spotlight (10W front)
        translate([0, -HEAD_D/2, HEAD_H*0.2])
        cylinder(d=18, h=10);
        // FSO laser comm (top-front)
        translate([0, -HEAD_D*0.3, HEAD_H - 8])
        cylinder(d=12, h=10);
        // Coupling underside (identical to leg coupling)
        translate([0, 0, -1])
        cylinder(d=COUPLING_DIA + 2, h=COUPLING_H + 2);
    }
}

module pan_tilt_base() {
    // Pan-axis housing
    difference() {
        cylinder(d=50, h=20);
        cylinder(d=MOTOR_FEMUR_DIA + 2, h=21);
        // Bearing recess
        translate([0, 0, 12])
        difference() {
            cylinder(d=32, h=9);
            cylinder(d=22, h=9);
        }
    }
}

module full_assembly() {
    // Pan base
    color("DimGray") pan_tilt_base();
    // Head (slightly raised for tilt axis)
    color("SlateGray", 0.9)
    translate([0, 0, 25])
    head_body();
    // RPLIDAR (transparent for preview)
    color("DarkGray", 0.5)
    translate([0, 0, 25 + HEAD_H - 8])
    cylinder(d=68, h=30);
}

if (RENDER_PART == "head_body")      head_body();
else if (RENDER_PART == "pan_base")  pan_tilt_base();
else full_assembly();
