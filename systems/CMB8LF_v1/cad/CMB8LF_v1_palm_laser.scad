// ============================================================
// CMB8LF v1 — palm_laser.scad v2
// Laser Palm + 4-Finger Gripper
// Dimensions calculated: span 110mm · palm 70mm wide
// 808nm sinter · 976nm anneal · grip recesses compatible
// CC BY-NC 4.0 · Chrystal Moon Base · 2026
// ============================================================

include <CMB8LF_v1_vacuum_config.scad>

RENDER_PART = "full_assembly";

// ── PALM CORE (AL6061-T6) ────────────────────────────────────
module palm_core() {
    difference() {
        rounded_box(PALM_W, PALM_D, PALM_H, r=4);

        // Laser bore L1 (808nm sinter) — left of center
        translate([-LASER_SPACING/2, 0, -1])
        cylinder(d=LASER_BORE_DIA, h=PALM_H + 2);

        // Counter bore for lens barrel L1
        translate([-LASER_SPACING/2, 0, -1])
        cylinder(d=5.2, h=10);

        // Laser bore L2 (976nm anneal) — right of center
        translate([LASER_SPACING/2, 0, -1])
        cylinder(d=LASER_BORE_DIA, h=PALM_H + 2);

        // Counter bore for lens barrel L2
        translate([LASER_SPACING/2, 0, -1])
        cylinder(d=5.2, h=10);

        // MLX90614 pocket (between lasers, facing forward)
        translate([0, -PALM_D/4, PALM_H - 10])
        cylinder(d=4.8, h=12);

        // Driver PCB recess (back of palm)
        translate([0, 0, PALM_H - 20])
        rounded_box(PALM_W - 8, PALM_D - 8, 22, r=2);

        // JST-SH connector recess (bottom right, rear)
        translate([PALM_W/2 - 10, PALM_D/2 - 6, PALM_H - 14])
        cube([12, 8, 15]);

        // Thermal pad surface (rear)
        translate([0, PALM_D/2 - 2, PALM_H * 0.3])
        cube([PALM_W - 8, 3, PALM_H * 0.5], center=true);

        // Finger servo holes (4× side)
        for (x = [-PALM_W * 0.28, PALM_W * 0.28])
        for (side = [-1, 1]) {
            translate([x, side * (PALM_D/2), PALM_H * 0.45])
            rotate([90, 0, 0])
            cylinder(d=9, h=PALM_D + 2);
            // M2 bevestigingsbouten servo
            translate([x, side * (PALM_D/2), PALM_H * 0.65])
            rotate([90, 0, 0])
            cylinder(d=2.2, h=PALM_D + 2);
        }

        // M2 heat-set (4× corners for PEEK-CF shell)
        for (x = [-PALM_W/2 + 5, PALM_W/2 - 5])
        for (y = [-PALM_D/2 + 5, PALM_D/2 - 5])
        translate([x, y, PALM_H - 7])
        heat_set(2.2, 7);

        // Coupling to tibia (top)
        translate([0, 0, PALM_H - COUPLING_H])
        cylinder(d=COUPLING_DIA + 2, h=COUPLING_H + 2);
    }

    // Laser cooling fin (small aluminium fin on the back)
    translate([0, PALM_D/2, PALM_H * 0.4])
    cube([PALM_W * 0.6, 4, PALM_H * 0.3], center=true);
}

// ── GRIJPERVINGER ────────────────────────────────────────────
// Box grip span: 110mm → fingers must reach 110/2 = 55mm
// Finger length: 55mm · width: 12mm · thickness: 10mm

module finger() {
    difference() {
        union() {
            // Finger body
            rounded_box(FINGER_W, FINGER_H, FINGER_L, r=2);
            // Scharniercilinderr
            translate([0, 0, FINGER_L - 6])
            rotate([90, 0, 0])
            cylinder(d=FINGER_W, h=FINGER_H + 4, center=true);
        }

        // Weight saving
        translate([0, 0, FINGER_L * 0.3])
        rounded_box(FINGER_W - 5, FINGER_H - 4,
                    FINGER_L * 0.5, r=1);

        // Servo arm coupling
        translate([0, 0, FINGER_L - 10])
        cylinder(d=5, h=12);

        // Grip profile underside (self-centering ridges)
        for (z = [4 : 7 : FINGER_L * 0.65])
        translate([0, FINGER_H/2, z])
        rotate([45, 0, 0])
        cube([FINGER_W + 2, 2.5, 2.5], center=true);
    }
}

// ── PALM SHELL (PEEK-CF outside) ─────────────────────────
module palm_shell() {
    difference() {
        rounded_box(PALM_W + 6, PALM_D + 6, PALM_H - 5, r=5);
        // Palm core recess
        translate([0, 0, 2])
        rounded_box(PALM_W + 1, PALM_D + 1, PALM_H, r=3);
        // Laser windows (2 holes front)
        translate([-LASER_SPACING/2, -PALM_D/2 - 1, 4])
        cylinder(d=4, h=8);
        translate([LASER_SPACING/2, -PALM_D/2 - 1, 4])
        cylinder(d=4, h=8);
        // Camera window (MLX)
        translate([0, -PALM_D/2 - 1, PALM_H - 12])
        cylinder(d=5, h=8);
    }
}

// ── FULL ASSEMBLY ────────────────────────────────────────
module full_assembly() {
    // Aluminium palmkern
    color("Silver") palm_core();

    // PEEK-CF shell
    color("DimGray", 0.5)
    translate([0, 0, 2]) palm_shell();

    // 4 fingers
    finger_color = "SlateGray";
    finger_offset_x = GRIP_SPAN/2 - FINGER_W/2;  // 49mm from center

    color(finger_color, 0.9) {
        // Finger 1 — front left (closes toward center)
        translate([-finger_offset_x, -(PALM_D/2 + FINGER_L * 0.5), PALM_H/2])
        rotate([15, 0, 0]) finger();

        // Finger 2 — front right
        translate([finger_offset_x, -(PALM_D/2 + FINGER_L * 0.5), PALM_H/2])
        rotate([15, 0, 0]) finger();

        // Finger 3 — rear left
        translate([-finger_offset_x, PALM_D/2 + FINGER_L * 0.5, PALM_H/2])
        rotate([-15, 0, 0]) finger();

        // Finger 4 — rear right
        translate([finger_offset_x, PALM_D/2 + FINGER_L * 0.5, PALM_H/2])
        rotate([-15, 0, 0]) finger();
    }

    // Laser indicators
    color("Red", 0.7)
    translate([-LASER_SPACING/2, 0, -8])
    cylinder(d=2.5, h=9);

    color("LimeGreen", 0.7)
    translate([LASER_SPACING/2, 0, -8])
    cylinder(d=2.5, h=9);

    // Span reference line (preview aid)
    color("Cyan", 0.2)
    translate([0, 0, PALM_H/2])
    cube([GRIP_SPAN, 1, 1], center=true);
}

// ── BOX GRIP PREVIEW (how the fingers close) ───────────────────
module box_grip_closed() {
    color("Silver") palm_core();
    // Fingers closed around 104mm object
    for (a = [0, 90, 180, 270])
    rotate([0, 0, a])
    translate([GRIP_SPAN/2 - FINGER_W/2, 0, PALM_H/2])
    rotate([0, 0, a < 180 ? 0 : 0])
    color("SlateGray") finger();
}

// ── RENDER ───────────────────────────────────────────────────
if      (RENDER_PART == "palm_core")    palm_core();
else if (RENDER_PART == "finger")       finger();
else if (RENDER_PART == "palm_shell")  palm_shell();
else if (RENDER_PART == "box_grip")     box_grip_closed();
else    full_assembly();
