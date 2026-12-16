// ============================================================
// CMB8LF v1 — body_chassis.scad
// Body Chassis — Spin Geometrie · 9 Koppelingspunten
// PEEK-CF · Two halves (too large for 1 print)
// CC BY-NC 4.0 · Chrystal Moon Base · 2026
// ============================================================

include <CMB8LF_v1_vacuum_config.scad>

// RENDER_PART = "top_half" / "bottom_half" / "full_preview"
RENDER_PART = "full_preview";

// Spider-shaped body: elliptical, widest in the middle
module body_outline(h) {
    // Complex spider shape via hull of ellipses
    hull() {
        // Middle (widest)
        translate([0, 0, 0])
        linear_extrude(h)
        scale([BODY_W_MAX/2, BODY_W_MAX/2.5])
        circle(d=1);

        // Front (narrower — head position)
        translate([BODY_L*0.35, 0, 0])
        linear_extrude(h)
        scale([BODY_W_FRONT/2, BODY_W_FRONT/3])
        circle(d=1);

        // Rear (narrower)
        translate([-BODY_L*0.35, 0, 0])
        linear_extrude(h)
        scale([BODY_W_REAR/2, BODY_W_REAR/3])
        circle(d=1);
    }
}

module body_full() {
    difference() {
        // Buitenvorm
        body_outline(BODY_H);

        // Hollow inner core (electronics bay)
        translate([0, 0, PEEK_WALL])
        hull() {
            translate([0, 0, 0])
            linear_extrude(BODY_H - PEEK_WALL)
            scale([(BODY_W_MAX - 2*PEEK_WALL*2)/2,
                   (BODY_W_MAX/2.5 - PEEK_WALL*2)])
            circle(d=1);

            translate([BODY_L*0.35 - PEEK_WALL, 0, 0])
            linear_extrude(BODY_H - PEEK_WALL)
            scale([(BODY_W_FRONT - 2*PEEK_WALL*2)/2,
                   (BODY_W_FRONT/3 - PEEK_WALL)])
            circle(d=1);

            translate([-(BODY_L*0.35 - PEEK_WALL), 0, 0])
            linear_extrude(BODY_H - PEEK_WALL)
            scale([(BODY_W_REAR - 2*PEEK_WALL*2)/2,
                   (BODY_W_REAR/3 - PEEK_WALL)])
            circle(d=1);
        }

        // 8 leg coupling points (around)
        // Position determined by LEG_ANGLES
        leg_positions = [
            // [x_offset, y_offset, angle] for each leg
            [BODY_L*0.30,  BODY_W_MAX*0.38, 0],   // leg 1 front-left
            [BODY_L*0.30, -BODY_W_MAX*0.38, 0],   // leg 2 front-right
            [BODY_L*0.12,  BODY_W_MAX*0.48, 0],   // leg 3 mid-front-left
            [BODY_L*0.12, -BODY_W_MAX*0.48, 0],   // leg 4 mid-front-right
            [-BODY_L*0.12, BODY_W_MAX*0.48, 0],   // leg 5 mid-rear-left
            [-BODY_L*0.12,-BODY_W_MAX*0.48, 0],   // leg 6 mid-rear-right
            [-BODY_L*0.30, BODY_W_MAX*0.38, 0],   // leg 7 rear-left
            [-BODY_L*0.30,-BODY_W_MAX*0.38, 0],   // leg 8 rear-right
        ];

        for (pos = leg_positions)
        translate([pos[0], pos[1], 0])
        cylinder(d=COUPLING_DIA + 2, h=BODY_H + 2);

        // Head coupling (front-middle, low)
        translate([BODY_L*0.42, 0, BODY_H/2 - 10])
        rotate([0, 90, 0])
        cylinder(d=COUPLING_DIA + 2, h=30);

        // Pi5 recess (central, at the top)
        translate([-15, -20, PEEK_WALL + 2])
        cube([90, 40, 20]);

        // Battery bay (middle)
        translate([-60, -40, PEEK_WALL + 2])
        cube([120, 80, BODY_H - PEEK_WALL - 4]);

        // Center line for 2-part print
        translate([-BODY_L*0.5 - 1, -5, -1])
        cube([BODY_L + 2, 10, BODY_H + 2]);
    }

    // Internal stiffening ribs
    for (y = [-30, 0, 30])
    translate([-BODY_L*0.3, y, PEEK_WALL])
    cube([BODY_L*0.6, PEEK_WALL, BODY_H - 2*PEEK_WALL]);
}

// ── RENDER ───────────────────────────────────────────────────
if (RENDER_PART == "full_preview") {
    color("DarkSlateGray", 0.9) body_full();
} else if (RENDER_PART == "top_half") {
    intersection() {
        body_full();
        translate([-BODY_L/2, 0, 0])
        cube([BODY_L, BODY_W_MAX, BODY_H]);
    }
} else if (RENDER_PART == "bottom_half") {
    intersection() {
        body_full();
        translate([-BODY_L/2, -BODY_W_MAX, 0])
        cube([BODY_L, BODY_W_MAX, BODY_H]);
    }
}
