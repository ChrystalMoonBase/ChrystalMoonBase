// ============================================================
// CMB8LF v1 — COMPLETE LEG MODULE
// Skeleton + cooling + shield layer — print-ready
// Reference: Arachnid M-X1 render + femur_config.scad specs
// Printer: Voron 2.4 · Rapido HF 2 UHF · Klipper
// ============================================================
// USAGE:
//   SHOW_SKELETON = true  → print in Prusament PC Space Grade Black
//   SHOW_ARMOR    = true  → print in Prusament PC Space Grade Black (shield)
//   SHOW_THERMAL  = true  → cooling channels visible
//   SHOW_ASSEMBLY = true  → full leg assembled
// ============================================================

$fn = 24; // 24 for test, 80 for final print

// ── RENDER MODE ──────────────────────────────────────────────
SHOW_SKELETON = true;
SHOW_ARMOR    = true;
SHOW_THERMAL  = false; // set true to check the cooling channels
SHOW_ASSEMBLY = true;

// ── SERVO SPECS ───────────────────────────────────────────────
// Hip — DS3240
ds3240_w      = 40.5;
ds3240_d      = 20.5;
ds3240_h      = 40.0;
ds3240_shaft  = 33.0;  // shaft height from mounting surface
ds3240_shaft_d = 5.9;
ds3240_mount  = 28.0;  // M3 hole spacing

// Femur — DS3225
ds3225_w      = 40.5;
ds3225_d      = 20.5;
ds3225_h      = 38.0;
ds3225_shaft  = 32.0;
ds3225_shaft_d = 5.9;
ds3225_mount  = 28.0;

// Tibia — DS3218
ds3218_w      = 40.5;
ds3218_d      = 20.5;
ds3218_h      = 36.0;
ds3218_shaft  = 30.0;
ds3218_shaft_d = 5.9;
ds3218_mount  = 28.0;

// ── BEARING: F688-2RS ──────────────────────────────────────────
brg_od        = 16.0;
brg_id        = 8.0;
brg_h         = 5.0;
brg_tol       = 0.1;   // H7 press fit
brg_clr       = 0.3;   // running clearance

// ── LEG DIMENSIONS ───────────────────────────────────────────
femur_len     = 122.0; // center-to-center
tibia_len     = 95.0;  // center-to-center
hip_offset    = 18.0;  // hip arm length

// ── PRINT PARAMETERS ─────────────────────────────────────────
wall          = 5.0;
armor_wall    = 2.5;
thermal_gap   = 1.2;   // air gap skeleton→shield
tol_fit       = 0.2;   // general
tol_snap      = 0.3;   // snap-fit
heatset_d     = 3.2;   // M3 heat-set insert diameter
heatset_dep   = 6.0;   // M3 heat-set insert depth (CORRECTION: 6.0 not 4.0)
m3_clear      = 3.4;   // M3 doorsteekgat
rib_w         = 1.5;   // stiffening rib thickness
cool_slot_w   = 3.0;   // cooling channel width
cool_slot_d   = 2.5;   // cooling channel depth
vent_w        = 1.8;   // ventilation slot in shield
cable_ch_w    = 8.0;   // cable channel width
cable_ch_h    = 6.0;   // cable channel height

// ── QUICK RELEASE ─────────────────────────────────────────────
qr_pin_d      = 3.2;   // lock pin diameter
qr_spring_w   = 1.5;   // spring groove width
qr_depth      = 12.0;  // insertion channel depth
qr_catch_d    = 4.5;   // click-catch diameter

// ============================================================
// HELPER MODULES
// ============================================================

module m3_heatset(depth = heatset_dep) {
    cylinder(d = heatset_d, h = depth + 0.1);
}

module m3_through() {
    cylinder(d = m3_clear, h = 100, center = true);
}

module bearing_pocket(tol = brg_tol) {
    cylinder(d = brg_od + tol*2, h = brg_h + tol, center = false);
}

module servo_volume(w, d, h, clearance = tol_fit) {
    // Servo body + kabeluitgang
    translate([-w/2 - clearance, -d/2 - clearance, -clearance])
        cube([w + clearance*2, d + clearance*2, h + clearance*2]);
    // Cable exit, underside
    translate([-cable_ch_w/2, -d/2 - clearance, -clearance - cable_ch_h])
        cube([cable_ch_w, d + clearance*2, cable_ch_h + 1]);
}

// Ventilation slot array
module vent_slots(count, length, spacing) {
    for(i = [0:count-1])
        translate([0, i * spacing, 0])
            cube([length, vent_w, armor_wall + 1], center = true);
}

// Cooling fins along the servo body
module cooling_channels_side(servo_h, servo_d, count = 4) {
    spacing = (servo_h - wall) / (count + 1);
    for(i = [1:count])
        translate([-cool_slot_w/2, -servo_d/2 - cool_slot_d, i * spacing])
            cube([cool_slot_w, cool_slot_d + 0.1, cool_slot_w]);
}

// Thermal pad seat (flat recess for copper pad)
module thermal_pad_seat(w, d, depth = 0.8) {
    translate([-w/2, -d/2, -0.1])
        cube([w, d, depth + 0.1]);
}

// Rib structure
module ribs(length, height, count = 5) {
    spacing = length / (count + 1);
    for(i = [1:count])
        translate([i * spacing - length/2, 0, 0])
            cube([rib_w, wall + 2, height], center = true);
}

// Quick-release lock pin system
module quick_release_slot() {
    // Insteekkanaal
    translate([-qr_pin_d/2 - tol_snap, 0, 0])
        cube([qr_pin_d + tol_snap*2, qr_depth, qr_pin_d + tol_snap*2]);
    // Veergroef
    translate([-qr_spring_w/2, 0, -qr_pin_d])
        cube([qr_spring_w, qr_depth, qr_pin_d*2]);
    // Click catch
    translate([0, qr_depth - qr_catch_d/2, 0])
        sphere(d = qr_catch_d + tol_snap);
}

// MoS₂ dry lube snap connector (for shield panel)
module dovetail_male(h = 8) {
    linear_extrude(h)
        polygon(points=[[-2,0],[-4,6],[4,6],[2,0]]);
}

module dovetail_female(h = 8) {
    linear_extrude(h + 0.2)
        polygon(points=[
            [-2 - tol_snap, -0.1],
            [-4 - tol_snap, 6 + tol_snap],
            [4 + tol_snap, 6 + tol_snap],
            [2 + tol_snap, -0.1]
        ]);
}

// ============================================================
// SKELETON MODULES
// ============================================================

// ── HIP JOINT SKELETON ─────────────────────────────────────────
module hip_skeleton() {
    difference() {
        union() {
            // Hoofdbehuizing
            hull() {
                cube([ds3240_w + wall*2, ds3240_d + wall*2, ds3240_h + wall], center = true);
                translate([0, 0, -ds3240_h/2 - wall])
                    cylinder(d = ds3240_d + wall*2, h = 2, center = true);
            }
            // Bearing housing, top (dual support F688-2RS)
            translate([0, 0, ds3240_h/2 + wall/2])
                cylinder(d = brg_od + wall*2, h = brg_h*2 + wall);
            // Bearing housing, bottom
            translate([0, 0, -ds3240_h/2 - wall - brg_h*2])
                cylinder(d = brg_od + wall*2, h = brg_h*2 + wall);
            // Hip arm to femur
            translate([hip_offset/2, 0, ds3240_shaft/2])
                cube([hip_offset + brg_od + wall*2, brg_od + wall*2,
                      brg_h*2 + wall*2], center = true);
        }

        // Servo recess
        servo_volume(ds3240_w, ds3240_d, ds3240_h);

        // Bearing, top
        translate([0, 0, ds3240_h/2 + wall/2])
            bearing_pocket();
        // Bearing, bottom
        translate([0, 0, -ds3240_h/2 - wall - brg_h])
            bearing_pocket();
        // Shaft pass-through
        cylinder(d = brg_id + tol_fit*2, h = ds3240_h + wall*4, center = true);

        // M3 montagegaten servo
        for(x = [-ds3240_mount/2, ds3240_mount/2])
            translate([x, 0, -ds3240_h/2 - wall + heatset_dep])
                rotate([0,0,0]) m3_heatset();

        // Femur pivot bearing
        translate([hip_offset + brg_od/2 + wall, 0, ds3240_shaft/2])
            rotate([90, 0, 0])
                bearing_pocket(tol = brg_tol);

        // Cooling channels along the servo
        cooling_channels_side(ds3240_h, ds3240_d, count = 4);
        mirror([0, 1, 0]) cooling_channels_side(ds3240_h, ds3240_d, count = 4);

        // Quick release connection point for leg swap
        translate([0, ds3240_d/2 + wall - 1, 0])
            rotate([90, 0, 0]) quick_release_slot();

        // Cable channel, vertical
        translate([ds3240_w/2 - cable_ch_w/2, 0, 0])
            cube([cable_ch_w, cable_ch_w, ds3240_h + wall*2 + 2], center = true);

        // MoS₂ dry lube for shield panel
        translate([ds3240_w/2 + wall - 0.1, 0, 0])
            rotate([90, 0, 90]) dovetail_female(h = 10);
    }
}

// ── FEMUR SKELETON ─────────────────────────────────────────────
module femur_skeleton() {
    difference() {
        union() {
            // Main tube — D-profile for stiffness
            translate([0, 0, 0])
            difference() {
                cube([femur_len, ds3225_d + wall*2, ds3225_h/2 + wall], center = true);
                // Lightweight recess inside
                translate([0, 0, wall])
                    cube([femur_len - wall*4, ds3225_d + wall*2 - rib_w*2,
                          ds3225_h/2], center = true);
            }

            // Servo housing, central
            translate([0, 0, -ds3225_h/4])
                cube([ds3225_w + wall*2, ds3225_d + wall*2, ds3225_h/2 + wall],
                     center = true);

            // Pivot bearing housing proximal (toward hip)
            translate([-femur_len/2, 0, 0])
                rotate([90, 0, 0])
                    cylinder(d = brg_od + wall*2, h = brg_h*2 + wall, center = true);

            // Pivot bearing housing distal (toward tibia)
            translate([femur_len/2, 0, 0])
                rotate([90, 0, 0])
                    cylinder(d = brg_od + wall*2, h = brg_h*2 + wall, center = true);

            // Verstevigingsribben
            ribs(femur_len, ds3225_h/2 + wall, count = 5);
        }

        // Servo recess
        translate([0, 0, -wall/2])
            servo_volume(ds3225_w, ds3225_d, ds3225_h);

        // Servo shaft pass-through
        cylinder(d = ds3225_shaft_d + tol_fit*2, h = ds3225_h + wall*2, center = true);

        // Bearing proximal
        translate([-femur_len/2, 0, 0])
            rotate([90, 0, 0]) bearing_pocket();

        // Bearing distal
        translate([femur_len/2, 0, 0])
            rotate([90, 0, 0]) bearing_pocket();

        // Shaft pass-through, both ends
        for(x = [-femur_len/2, femur_len/2])
            translate([x, 0, 0])
                rotate([90, 0, 0])
                    cylinder(d = brg_id + tol_fit*2, h = brg_h*3 + wall*2, center = true);

        // M3 heat-set inserts servo mount
        for(sign = [-1, 1])
            translate([sign * ds3225_mount/2, 0, -ds3225_h/2 + heatset_dep - wall])
                m3_heatset();

        // Cooling channels above the servo (heat removal)
        for(i = [-1.5, -0.5, 0.5, 1.5])
            translate([i * 10, 0, ds3225_h/4 + wall/2])
                cube([cool_slot_w, ds3225_d + wall*2 + 1, cool_slot_d], center = true);

        // Cooling channels along the sides
        cooling_channels_side(ds3225_h, ds3225_d, count = 4);
        mirror([0, 1, 0]) cooling_channels_side(ds3225_h, ds3225_d, count = 4);

        // Cable channel along the femur
        translate([0, ds3225_d/2 + wall/2, -ds3225_h/4])
            cube([femur_len - wall*4, cable_ch_w, cable_ch_h], center = true);

        // Thermal pad seats on the servo contact surface
        translate([0, 0, ds3225_h/4])
            thermal_pad_seat(ds3225_w - wall, ds3225_d - wall);

        // MoS₂ dry lube receptors for shield panel (both sides)
        for(side = [-1, 1])
            translate([side * (femur_len/4), 0, ds3225_h/4 + wall - 0.1])
                rotate([0, 0, 0]) dovetail_female(h = 8);
    }
}

// ── TIBIA SKELETON ─────────────────────────────────────────────
module tibia_skeleton() {
    difference() {
        union() {
            // Main tube — tapered for weight/aesthetics
            hull() {
                translate([-tibia_len/2, 0, 0])
                    cube([1, ds3218_d + wall*2, ds3218_h/2 + wall], center = true);
                translate([tibia_len/2, 0, 0])
                    cube([1, ds3218_d + wall, ds3218_h/3 + wall], center = true);
            }

            // Servo housing
            translate([-tibia_len/4, 0, -ds3218_h/4])
                cube([ds3218_w + wall*2, ds3218_d + wall*2, ds3218_h/2 + wall],
                     center = true);

            // Pivot bearing housing, proximal
            translate([-tibia_len/2, 0, 0])
                rotate([90, 0, 0])
                    cylinder(d = brg_od + wall*2, h = brg_h*2 + wall, center = true);

            // Foot mount, distal
            translate([tibia_len/2 - wall, 0, 0])
                sphere(d = brg_od + wall*2);

            // Ribs
            ribs(tibia_len, ds3218_h/2 + wall, count = 4);
        }

        // Servo recess
        translate([-tibia_len/4, 0, -wall/2])
            servo_volume(ds3218_w, ds3218_d, ds3218_h);

        // Servo shaft
        translate([-tibia_len/4, 0, 0])
            cylinder(d = ds3218_shaft_d + tol_fit*2,
                     h = ds3218_h + wall*2, center = true);

        // Bearing proximal
        translate([-tibia_len/2, 0, 0])
            rotate([90, 0, 0]) bearing_pocket();
        translate([-tibia_len/2, 0, 0])
            rotate([90, 0, 0])
                cylinder(d = brg_id + tol_fit*2, h = brg_h*3, center = true);

        // M3 servo mounts
        for(sign = [-1, 1])
            translate([-tibia_len/4 + sign * ds3218_mount/2, 0,
                       -ds3218_h/2 + heatset_dep - wall])
                m3_heatset();

        // Koelkanalen
        cooling_channels_side(ds3218_h, ds3218_d, count = 3);
        mirror([0, 1, 0]) cooling_channels_side(ds3218_h, ds3218_d, count = 3);

        // Kabelgoot
        translate([0, ds3218_d/2 + wall/2, -ds3218_h/4])
            cube([tibia_len - wall*4, cable_ch_w, cable_ch_h], center = true);

        // Thermal pad
        translate([-tibia_len/4, 0, ds3218_h/4])
            thermal_pad_seat(ds3218_w - wall, ds3218_d - wall);

        // Laser module mount (6mm diameter, for red/green laser)
        translate([tibia_len/2 - wall*2, 0, ds3218_h/4])
            rotate([0, 90, 0])
                cylinder(d = 6.2, h = wall*2 + 1, center = true);  // red
        translate([tibia_len/2 - wall*2, ds3218_d/3, ds3218_h/4])
            rotate([0, 90, 0])
                cylinder(d = 6.2, h = wall*2 + 1, center = true);  // green

        // MoS₂ dry lube for shield panel
        for(side = [-1, 1])
            translate([side * tibia_len/4, 0, ds3218_h/4 + wall - 0.1])
                dovetail_female(h = 8);
    }
}

// ============================================================
// SHIELD / ARMOR MODULES
// ============================================================

// ── FEMUR SCHILDPANEEL ────────────────────────────────────────
module femur_armor() {
    difference() {
        union() {
            // Outer shell — closes around skeleton with thermal_gap clearance
            hull() {
                cube([femur_len + armor_wall*2,
                      ds3225_d + wall*2 + thermal_gap*2 + armor_wall*2,
                      ds3225_h/2 + wall + thermal_gap + armor_wall],
                     center = true);
            }
            // MoS₂ dry lube buttons that click into skeleton
            for(side = [-1, 1])
                translate([side * (femur_len/4),
                           ds3225_d/2 + wall + thermal_gap + armor_wall - 0.1,
                           ds3225_h/4 + wall])
                    rotate([90, 0, 0]) dovetail_male(h = 8);
        }

        // Skeleton + thermal gap recess
        cube([femur_len + tol_snap*2,
              ds3225_d + wall*2 + thermal_gap*2,
              ds3225_h/2 + wall + thermal_gap + 1],
             center = true);

        // Ventilation slots, top (heat outlet)
        for(i = [-2:2])
            translate([i * 18, 0, ds3225_h/4 + wall + thermal_gap/2 + armor_wall/2])
                cube([vent_w, ds3225_d + wall + thermal_gap, armor_wall + 1],
                     center = true);

        // Rib/panel detail (aesthetic + lightweight)
        for(i = [-1, 0, 1])
            translate([i * (femur_len/4), 0,
                       ds3225_h/4 + armor_wall + thermal_gap])
                cube([vent_w*3, ds3225_d + wall + thermal_gap*2 + armor_wall*2 + 1,
                      armor_wall + 0.5], center = true);
    }
}

// ── TIBIA SCHILDPANEEL ────────────────────────────────────────
module tibia_armor() {
    difference() {
        union() {
            // Tapered shell
            hull() {
                translate([-tibia_len/2, 0, 0])
                    cube([1, ds3218_d + wall*2 + thermal_gap*2 + armor_wall*2,
                          ds3218_h/2 + wall + thermal_gap + armor_wall],
                         center = true);
                translate([tibia_len/2, 0, 0])
                    cube([1, ds3218_d + wall + thermal_gap + armor_wall*2,
                          ds3218_h/3 + wall + thermal_gap + armor_wall],
                         center = true);
            }
            // MoS₂ dry-lube knobs
            for(side = [-1, 1])
                translate([side * tibia_len/4,
                           ds3218_d/2 + wall + thermal_gap + armor_wall - 0.1,
                           ds3218_h/4 + wall])
                    rotate([90, 0, 0]) dovetail_male(h = 8);
        }

        // Skeleton recess
        hull() {
            translate([-tibia_len/2, 0, 0])
                cube([1, ds3218_d + wall*2 + thermal_gap*2,
                      ds3218_h/2 + wall + thermal_gap + 1], center = true);
            translate([tibia_len/2, 0, 0])
                cube([1, ds3218_d + wall + thermal_gap,
                      ds3218_h/3 + wall + thermal_gap + 1], center = true);
        }

        // Laser windows (6mm + 0.5 clearance, for red + green laser)
        translate([tibia_len/2 - wall*2, 0, ds3218_h/4])
            rotate([0, 90, 0])
                cylinder(d = 7.0, h = armor_wall*3 + 1, center = true);
        translate([tibia_len/2 - wall*2, ds3218_d/3, ds3218_h/4])
            rotate([0, 90, 0])
                cylinder(d = 7.0, h = armor_wall*3 + 1, center = true);

        // Ventilatieslots
        for(i = [0:3])
            translate([-tibia_len/4 + i * 14, 0,
                       ds3218_h/4 + wall + thermal_gap/2 + armor_wall/2])
                cube([vent_w, ds3218_d + wall + thermal_gap,
                      armor_wall + 1], center = true);

        // Sensor window (optional ToF or IR)
        translate([tibia_len/2 - wall*3, -ds3218_d/3, ds3218_h/4])
            rotate([0, 90, 0])
                cylinder(d = 5.5, h = armor_wall*3, center = true);
    }
}

// ── HIP SCHILDPANEEL ─────────────────────────────────────────
module hip_armor() {
    difference() {
        // Round shell around the hip joint
        cylinder(d = ds3240_w + wall*2 + thermal_gap*2 + armor_wall*2,
                 h = ds3240_h + wall*2 + thermal_gap*2, center = true);

        // Hip skeleton recess
        cylinder(d = ds3240_w + wall*2 + thermal_gap*2,
                 h = ds3240_h + wall*2 + 1, center = true);

        // Shaft pass-through, top and bottom
        cylinder(d = brg_od + wall*2 + thermal_gap + 2,
                 h = ds3240_h + wall*4 + 2, center = true);

        // Ventilation slots (6 around)
        for(i = [0:5])
            rotate([0, 0, i * 60])
                translate([ds3240_w/2 + wall + thermal_gap/2, 0, 0])
                    cube([armor_wall + 1, vent_w*3, ds3240_h/2], center = true);

        // MoS₂ dry lube for body panel connection
        translate([0, ds3240_d/2 + wall + thermal_gap + armor_wall - 0.1, 0])
            rotate([90, 0, 0]) dovetail_female(h = 12);
    }
}

// ============================================================
// COOLING CHANNEL VISUALISATION (debug)
// ============================================================

module thermal_channels_debug() {
    color("cyan", 0.5) {
        // Femur cooling-air channels
        for(i = [-1.5, -0.5, 0.5, 1.5])
            translate([i * 10, 0, ds3225_h/4 + wall/2])
                cube([cool_slot_w, ds3225_d + wall*2 + 1, cool_slot_d], center = true);

        // Thermal pad position
        color("orange", 0.7)
            translate([0, 0, ds3225_h/4 - 0.8])
                cube([ds3225_w - wall, ds3225_d - wall, 0.8], center = true);

        // Air gap around skeleton
        color("lightblue", 0.2)
            cube([femur_len + armor_wall*2,
                  ds3225_d + wall*2 + thermal_gap*2,
                  ds3225_h/2 + wall + thermal_gap],
                 center = true);
    }
}

// ============================================================
// ASSEMBLY — FULL LEG
// ============================================================

module full_leg_assembly() {
    // ── HIP JOINT ──
    translate([0, 0, 0]) {
        if(SHOW_SKELETON)
            color("SteelBlue", 0.9) hip_skeleton();
        if(SHOW_ARMOR)
            color("DimGray", 0.7) hip_armor();
    }

    // ── FEMUR (rotation axis on hip pivot) ──
    translate([hip_offset + femur_len/2 + brg_od/2 + wall, 0, ds3240_shaft/2]) {
        if(SHOW_SKELETON)
            color("SteelBlue", 0.9) femur_skeleton();
        if(SHOW_ARMOR)
            color("DimGray", 0.7) femur_armor();
        if(SHOW_THERMAL)
            thermal_channels_debug();
    }

    // ── TIBIA (at the distal end of the femur) ──
    translate([hip_offset + femur_len + tibia_len/2 + brg_od + wall*2,
               0, ds3240_shaft/2]) {
        if(SHOW_SKELETON)
            color("SteelBlue", 0.85) tibia_skeleton();
        if(SHOW_ARMOR)
            color("DimGray", 0.65) tibia_armor();
    }

    // ── BEARINGS VISUALISATION ──
    if(SHOW_SKELETON) {
        // Hip top bearing
        color("Silver")
            translate([0, 0, ds3240_h/2 + wall/2])
                cylinder(d = brg_od, h = brg_h);
        // Hip lower bearing
        color("Silver")
            translate([0, 0, -ds3240_h/2 - wall - brg_h])
                cylinder(d = brg_od, h = brg_h);
        // Femur pivot bearing
        color("Silver")
            translate([hip_offset + brg_od/2 + wall, -brg_h/2, ds3240_shaft/2])
                rotate([90, 0, 0])
                    cylinder(d = brg_od, h = brg_h);
    }
}

// ============================================================
// RENDER — choose what you want to see
// ============================================================

if(SHOW_ASSEMBLY) {
    full_leg_assembly();
} else {
    // Render separately for printing:
    // Skeleton
    if(SHOW_SKELETON) {
        translate([0, 0, 0])       color("SteelBlue") hip_skeleton();
        translate([200, 0, 0])     color("SteelBlue") femur_skeleton();
        translate([400, 0, 0])     color("SteelBlue") tibia_skeleton();
    }
    // Shields
    if(SHOW_ARMOR) {
        translate([0, 100, 0])     color("DimGray") hip_armor();
        translate([200, 100, 0])   color("DimGray") femur_armor();
        translate([400, 100, 0])   color("DimGray") tibia_armor();
    }
}

// ============================================================
// PRINT INSTRUCTIONS
// ── SKELETON (SteelBlue) ──────────────────────────────────────
//   Material : Prusament PC Space Grade Black
//   Layer     : 0.2mm structural
//   Infill    : 40-60% gyroid  // PC Space Grade: verify bed adhesion (glue stick + 100°C)
//   Supports  : organic (bearing housings only)
//   Orientation: femur flat, tibia tapered end up
//
// ── SHIELD (DimGray) ────────────────────────────────────────
//   Material : Prusament PC Space Grade Black
//   Layer     : 0.15mm detail
//   Infill    : 20-30% gyroid     // PC Space Grade: enclosure mandatory
//   Supports  : minimal (dovetails are self-supporting)
//   Orientation: inner face on the bed
//
// ── LAGERS ──────────────────────────────────────────────────
//   F688-2RS (8x16x5mm) x2 per joint = 6 per leg
//   6 legs structural + 2 arms = 48 bearings in total
//
// ── HEAT-SET INSERTS ────────────────────────────────────────
//   M3 x 6.0mm depth — press in with 200°C soldering iron
//   Per leg: 6 servo mounts + 4 lid = 10 inserts
//
// ── LASER MODULES ───────────────────────────────────────────
//   Tibia distal: 2x 6mm hole — red 650nm + green 520nm
//   Slide in after print, clamps on snap (no glue needed (EP21TDCHT if structural))
// ============================================================
