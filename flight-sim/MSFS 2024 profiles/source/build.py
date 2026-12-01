"""Build MSFS 2024 control profiles for the MOZA MTQ, AB6 and MRP.

Templates in ./templates are the user's own blank exports from MSFS 2024
(Settings > Controls > device > gear menu > Export). This script fills in
bindings and writes importable .xml files one folder up.

Binding syntax (from bound MSFS exports):
  <Action ActionName="KEY_X" ... Flag="2">
      <Primary>
          <KEY Information="Joystick Button 7">6</KEY>
      </Primary>
  </Action>
Button N -> value N-1. Axes: L-Axis X/Y/Z = 1026/1042/1058,
R-Axis X/Y/Z (rX/rY/rZ) = 770/786/802, Slider X = 514.
POV: Up 256, Right 257, Down 258, Left 259.
Flag 2 = button/press, Flag 4 = full axis.

Run: python build.py
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TPL = os.path.join(HERE, "templates")
OUT = os.path.dirname(HERE)

AXES = {
    "X": ("Joystick L-Axis X ", 1026),
    "Y": ("Joystick L-Axis Y ", 1042),
    "Z": ("Joystick L-Axis Z ", 1058),
    "rX": ("Joystick R-Axis X ", 770),
    "rY": ("Joystick R-Axis Y ", 786),
    "rZ": ("Joystick R-Axis Z ", 802),
    "SliderX": ("Joystick Slider X ", 514),
}
POV = {
    "up": ("Joystick Pov Up", 256),
    "right": ("Joystick Pov Right", 257),
    "down": ("Joystick Pov Down", 258),
    "left": ("Joystick Pov Left", 259),
}


def btn(n):
    return ("Joystick Button %d" % n, n - 1, 2)


def axis(name):
    i, v = AXES[name]
    return (i, v, 4)


def pov(d):
    i, v = POV[d]
    return (i, v, 2)


def build(template, out_name, friendly, bindings, axis_tweaks=None):
    """bindings: list of (context, action, (info, value, flag))."""
    with open(os.path.join(TPL, template), encoding="utf-8") as f:
        lines = f.read().split("\n")

    # Friendly name shown in the MSFS profile list.
    for i, l in enumerate(lines):
        if l.startswith("<FriendlyName"):
            lines[i] = re.sub(r">[^<]*<", ">%s<" % friendly, l)
            break

    for name, attrs in (axis_tweaks or {}).items():
        for i, l in enumerate(lines):
            if '<Axis AxisName="%s"' % name in l:
                for k, v in attrs.items():
                    l = re.sub(r'%s="[^"]*"' % k, '%s="%s"' % (k, v), l)
                lines[i] = l

    used = set()
    grouped = {}
    for ctx, action, (info, value, flag) in bindings:
        if (info, value) in used:
            sys.exit("%s: input %s bound twice" % (out_name, info))
        used.add((info, value))
        grouped.setdefault((ctx, action), []).append((info, value, flag))

    for (ctx, action), keys in grouped.items():
        if len(keys) > 2:
            sys.exit("%s: %s has more than two inputs" % (out_name, action))
        cur = None
        hit = None
        for i, l in enumerate(lines):
            m = re.search(r'<Context ContextName="([^"]+)"', l)
            if m:
                cur = m.group(1)
            elif cur == ctx and 'ActionName="%s"' % action in l:
                hit = i
                break
        if hit is None:
            sys.exit("%s: %s/%s not in template" % (out_name, ctx, action))
        l = lines[hit].rstrip()
        indent = l[: len(l) - len(l.lstrip("\t"))]
        flag = keys[0][2]
        head = re.sub(r'Flag="\d+"', 'Flag="%d"' % flag, l[:-2].rstrip()) + ">"
        block = [head]
        for slot, (info, value, _f) in zip(("Primary", "Secondary"), keys):
            block += [
                indent + "\t<%s>" % slot,
                indent + '\t\t<KEY Information="%s">%d</KEY>' % (info, value),
                indent + "\t</%s>" % slot,
            ]
        block.append(indent + "</Action>")
        lines[hit : hit + 1] = block

    path = os.path.join(OUT, out_name)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines))
    print("wrote %s (%d bindings)" % (out_name, len(bindings)))


A, P, BC, SF = "AIRCRAFT", "PLANE", "BASIC_CONTROL", "SURFACES"

# ---------------- MTQ, Airplanes slot ----------------
mtq_common = [
    (A, "KEY_SPOILERS_ON", btn(31)),
    (A, "KEY_SPOILERS_OFF", btn(43)),
    (A, "KEY_AP_MASTER", btn(63)),
    (A, "KEY_TOGGLE_NAV_LIGHTS", btn(64)),
    (A, "KEY_AP_ALT_VAR_INC", btn(50)),
    (A, "KEY_AP_ALT_VAR_DEC", btn(51)),
    # 49 = rocker centre, deliberately unbound
    (P, "KEY_TOGGLE_TAIL_HOOK_HANDLE", btn(2)),
    (A, "KEY_PARKING_BRAKES", btn(7)),
    (A, "KEY_MASTER_CAUTION_ACKNOWLEDGE", btn(8)),
    (A, "KEY_COM_RADIO_WHOLE_DEC", btn(11)),
    (A, "KEY_COM_RADIO_WHOLE_INC", btn(12)),
    (A, "KEY_COM1_RADIO_SWAP", btn(13)),
    (A, "KEY_COM_RADIO_FRACT_DEC", btn(14)),
    (A, "KEY_COM_RADIO_FRACT_INC", btn(15)),
    (A, "KEY_XPNDR_IDENT_ON", btn(16)),
    (A, "KEY_TOGGLE_STARTER1", btn(23)),
    (A, "KEY_MASTER_BATTERY_ON", btn(25)),
    (A, "KEY_MASTER_BATTERY_OFF", btn(26)),
    (A, "KEY_LANDING_LIGHTS_ON", btn(27)),
    (A, "KEY_LANDING_LIGHTS_OFF", btn(28)),
    (A, "KEY_GEAR_UP", btn(29)),
    (A, "KEY_GEAR_DOWN", btn(30)),
]

twin_carrier = [
    (A, "KEY_THROTTLE1_AXIS_SET_EX1", axis("rX")),
    (A, "KEY_THROTTLE2_AXIS_SET_EX1", axis("rY")),
    (A, "KEY_AUTO_THROTTLE_ARM", btn(65)),
    (A, "KEY_TOGGLE_LAUNCH_BAR_SWITCH", btn(9)),
    (A, "KEY_TOGGLE_STARTER2", btn(24)),
    (A, "KEY_FLAPS_UP", btn(40)),
    (A, "KEY_FLAPS_DOWN", btn(36)),
]

f18 = mtq_common + twin_carrier + [
    (A, "KEY_FLAPS_1", btn(38)),
    (A, "KEY_TOGGLE_WING_FOLD", btn(3)),
    (A, "KEY_APU_STARTER", btn(5)),
    (A, "KEY_STROBES_TOGGLE", btn(52)),
]
f14 = mtq_common + twin_carrier  # 52-54 left for the add-on's wing sweep
f16 = mtq_common + [
    (A, "KEY_THROTTLE_AXIS_SET_EX1", axis("rX")),
    (A, "KEY_STROBES_TOGGLE", btn(52)),
]

# Single-engine prop trainer (career / flight-training missions: C172 etc.)
trainer = [b for b in mtq_common if b[1] != "KEY_TOGGLE_STARTER1"] + [
    (A, "KEY_THROTTLE_AXIS_SET_EX1", axis("rX")),
    (A, "KEY_AXIS_MIXTURE_SET", axis("rY")),
    (A, "KEY_FLAPS_UP", btn(40)),
    (A, "KEY_FLAPS_1", btn(39)),
    (A, "KEY_FLAPS_2", btn(38)),
    (A, "KEY_FLAPS_DOWN", btn(37)),
    (A, "KEY_FLAPS_DOWN", btn(36)),
    (A, "KEY_MAGNETO_START", btn(23)),
    (A, "KEY_MAGNETO_BOTH", btn(24)),
    (A, "KEY_STROBES_TOGGLE", btn(52)),
]

build("mtq_airplanes.xml", "MTQ - Airplanes - F-18 Super Hornet.xml", "MTQ F-18 Super Hornet", f18)
build("mtq_airplanes.xml", "MTQ - Airplanes - F-16 Viper.xml", "MTQ F-16 Viper", f16)
build("mtq_airplanes.xml", "MTQ - Airplanes - F-14 Tomcat.xml", "MTQ F-14 Tomcat", f14)
build("mtq_airplanes.xml", "MTQ - Airplanes - Trainer (single prop).xml", "MTQ Trainer (single prop)", trainer)

# ---------------- MTQ, General slot (same for all jets) ----------------
mtq_general = [
    ("MODES", "KEY_COCKPIT_RESET", btn(62)),
    ("INGAME_UI", "KEY_ATC", btn(55)),
    ("MODES", "KEY_CYCLE_PILOTVIEW_BACK", btn(54)),
    ("MODES", "KEY_CYCLE_PILOTVIEW_NEXT", btn(53)),
    ("INGAME_UI", "KEY_ACTIVE_PAUSE_TOGGLE", btn(61)),
    ("MODE_PAUSE", "KEY_PAUSE_TOGGLE", btn(60)),
    ("COCKPIT_GLOBAL_CAMERA", "KEY_ZOOM_COCKPIT", btn(59)),
    ("COCKPIT_GLOBAL_CAMERA", "KEY_DEZOOM_COCKPIT", btn(58)),
    ("ALWAYS", "KEY_VR_RESET_VIEW", btn(57)),
    ("RTC", "KEY_TOGGLE_ALL_AIRCRAFT_DOORS", btn(6)),
    ("MODES", "KEY_TOGGLE_COCKPIT_CAMERA", btn(17)),
    ("MODES", "KEY_TOGGLE_EXTERNAL_CAMERA", btn(18)),
    ("MODES", "TOGGLE_CAMERA_DRONE", btn(19)),
]
build("mtq_general.xml", "MTQ - General - all jets.xml", "MTQ General (jets)", mtq_general)

# ---------------- AB6 stick ----------------
ab6_air = [
    (SF, "KEY_AXIS_AILERONS_SET", axis("X")),
    (SF, "KEY_AXIS_ELEVATOR_SET", axis("Y")),
    (A, "KEY_AUTOPILOT_OFF", btn(6)),
    (A, "KEY_SMOKE_TOGGLE", btn(2)),
    (BC, "KEY_BRAKES", btn(3)),
    (A, "KEY_ELEV_TRIM_DN", pov("up")),
    (A, "KEY_ELEV_TRIM_UP", pov("down")),
    (A, "KEY_AILERON_TRIM_LEFT", pov("left")),
    (A, "KEY_AILERON_TRIM_RIGHT", pov("right")),
    (A, "KEY_ELEV_TRIM_DN", btn(22)),
    (A, "KEY_ELEV_TRIM_UP", btn(23)),
    (A, "KEY_RUDDER_TRIM_LEFT", btn(49)),
    (A, "KEY_RUDDER_TRIM_RIGHT", btn(50)),
    ("INSTRUMENTS_CONTROL", "KEY_ENGINE_AUTO_START", btn(51)),
]
# Buttons 22/23 land in the Secondary slot of the same trim actions.
build("ab6_airplanes.xml", "AB6 - Airplanes - all jets.xml", "AB6 Jets", ab6_air)

build("ab6_general.xml", "AB6 - General - all jets.xml", "AB6 General (jets)",
      [("ALWAYS", "KEY_SWITCH_VR", btn(4))])

# ---------------- MRP pedals ----------------
mrp = [
    (BC, "KEY_AXIS_RUDDER_SET", axis("rZ")),
    (BC, "KEY_AXIS_LEFT_BRAKE_SET", axis("rX")),
    (BC, "KEY_AXIS_RIGHT_BRAKE_SET", axis("rY")),
]
build("mrp_airplanes.xml", "MRP pedals - Airplanes - all jets.xml", "MRP Pedals (jets)", mrp,
      axis_tweaks={"rX": {"AxisDeadZone": 3}, "rY": {"AxisDeadZone": 3}})
