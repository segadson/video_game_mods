# MSFS 2024 MOZA profiles

Importable control profiles for MSFS 2024 (Steam), built from your own blank exports so the device names and IDs match your PC. Bindings follow the MSFS 2024 key maps in `MTQ key maps/` and the MSFS tables in `Flight Sim Bindings.md`.

## Which file goes where

In MSFS: **Settings > Controls**, pick the device at the top, choose the slot (**General** or **Airplanes**), then the gear menu > **Import** and pick the file.

| File | Device | Slot |
| --- | --- | --- |
| `MTQ - General - all jets.xml` | MOZA MTQ Throttle Panel | General |
| `MTQ - Airplanes - F-18 Super Hornet.xml` | MOZA MTQ Throttle Panel | Airplanes |
| `MTQ - Airplanes - F-16 Viper.xml` | MOZA MTQ Throttle Panel | Airplanes |
| `MTQ - Airplanes - F-14 Tomcat.xml` | MOZA MTQ Throttle Panel | Airplanes |
| `MTQ - Airplanes - Trainer (single prop).xml` | MOZA MTQ Throttle Panel | Airplanes |
| `AB6 - General - all jets.xml` | MOZA AB6 FFB Base | General |
| `AB6 - Airplanes - all jets.xml` | MOZA AB6 FFB Base | Airplanes |
| `MRP pedals - Airplanes - all jets.xml` | MOZA MRP Rudder Pedals | Airplanes |

Import all four MTQ Airplanes files, then pick the one for the plane you're flying from the profile list before a flight (MTQ F-18 Super Hornet / MTQ F-16 Viper / MTQ F-14 Tomcat / MTQ Trainer). Use **MTQ Trainer** for the career and flight-training missions (Cessna 172 and other single-engine props). Stick, pedals and the General slots are the same for every plane.

## After importing, check these once

1. **Duplicate axes.** MSFS auto-binds axes to new devices. In each device's Airplanes profile, search "axis" and clear anything not listed below (in particular the AB6 twist on rudder, and any MTQ axis on ailerons/elevator).
2. **Throttle direction.** Push the MTQ levers forward in the Controls screen. If the throttle bar goes the wrong way, tick **Reverse axis** on Throttle 1 / Throttle 2 (or Throttle for the Viper).
3. **Toe brakes.** Press each toe brake in the Controls screen. If left and right are swapped, swap rX / rY. If the jet sits with brakes on when the pedals are released, tick Reverse axis on both brake axes.
4. **Assisted rudder off:** Assistance > Piloting.
5. **Mini-stick on the MHG** must be in hat (POV) mode in MOZA Cockpit for the trim hat to work. Buttons 22 / 23 are a backup.

## What's bound

**AB6 (Airplanes):** X ailerons, Y elevator, 6 autopilot off, 2 smoke, 3 brakes (hold), hat = elevator trim up/down and aileron trim left/right, 22 / 23 elevator trim down / up, 49 / 50 rudder trim left / right, 51 engine autostart. Twist (RZ) unbound. **AB6 (General):** 4 toggle VR.

**MRP pedals:** rZ rudder, rX left toe brake, rY right toe brake (3% deadzone on the brakes).

**MTQ (Airplanes, all three jets):** 31 / 43 spoilers on / off, 63 autopilot master, 64 nav lights, 50 / 51 AP altitude up / down, 2 tail hook, 7 parking brake, 8 master caution, 11 / 12 COM1 MHz down / up, 13 COM1 swap, 14 / 15 COM1 kHz down / up, 16 transponder ident, 23 starter 1, 25 / 26 battery on / off, 27 / 28 landing lights on / off, 29 / 30 gear up / down. Button 49 (rocker centre) is left unbound.

- **F-18:** RX / RY throttle 1 / 2, 40 flaps up, 38 flaps 1, 36 flaps down, 3 wing fold, 5 APU, 9 launch bar, 24 starter 2, 52 strobes, 65 autothrottle.
- **F-14:** same as F-18 without flaps 1, wing fold, APU and strobes. 52 / 53 / 54 are left for the add-on's wing sweep. Note that the General profile puts cockpit view next / previous on 53 / 54, so clear those in the General slot if you bind wing sweep there.
- **Trainer (single prop):** RX throttle, RY mixture, flap lever 40 up / 39 flaps 1 / 38 flaps 2 / 37 and 36 full, 3-way switch 23 = magnetos START (crank), 24 = magnetos BOTH (run), 52 strobes. Starter-1 on 23 is replaced by the magnetos.
- **F-16:** RX single throttle, 52 strobes. No flaps, launch bar, APU or autothrottle.

**MTQ (General):** 62 reset cockpit view, 57 VR recenter, 55 ATC window, 53 / 54 cockpit view next / previous, 61 active pause, 60 pause, 59 / 58 zoom in / out, 6 canopy (toggle aircraft doors), 17 / 18 / 19 cockpit / external / drone camera.

## Not bound (no matching MSFS command in your exports)

- **10 catapult fire** and **takeoff assist**: your MSFS build has no takeoff-assist command in the list, so 9 is bound to the launch bar instead. Fire the catapult from the cockpit or the carrier's own control.
- **56 ATC / VATSIM push-to-talk:** set PTT in vPilot / the VATSIM client instead.
- **MTQ mini-stick look axes:** left off so it can't nudge your view in VR. Bind them by hand if you fly on the monitor.

## Rebuilding

`source/build.py` regenerates the files from the blank exports in `source/templates/`. Edit the binding lists and run `python build.py`.
