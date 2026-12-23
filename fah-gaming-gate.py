#!/usr/bin/env python3
"""Dan gaming FAH gate (Dec 22, 2026). Andrew's flow, exactly:
FAH folds in background -> gaming launches (Heroic/Rocket League/Cemu/Dolphin)
-> FAH pauses -> ALL gaming processes quit -> FAH resumes automatically.
No manual toggles, no start/stop controls. Same gap-filler claim pattern
as the Scam Defense Dashboard gate: only folding this gate paused is
resumed; a pre-existing manual pause is never claimed. If another gate
(dashboard / AI File Indexer) currently claims the pause, this gate
leaves resuming to them. If folding resumes externally mid-game, it is
paused again so FAH never competes with a live game.

Detection is executable-based (argv[0] basename / flatpak app id arg),
never a bare cmdline substring, so shells or greps merely mentioning a
game cannot trip the gate."""
import json, os, subprocess, time

POLL = float(os.environ.get("DAN_GAMING_POLL_SECONDS", "3"))
QUIT_POLLS = int(os.environ.get("DAN_GAMING_QUIT_POLLS", "2"))  # debounce handoff gaps
STATE = os.environ.get("DAN_GAMING_STATE",
    os.path.expanduser("~/.local/state/dan-gaming/fah-gate-state.json"))
OTHER_GATES = [
    os.path.expanduser("~/scam-defense-dashboard/data/fah-gate-state.json"),
    os.path.expanduser("~/ai-file-indexer/fah-gate-state.json"),
]
GAMING_EXE = {"heroic", "heroic-run", "cemu", "cemu-wrapper", "cemu_relwithdebinfo",
              "dolphin-emu", "dolphin-emu-wrapper",
              "rocketleague.exe", "rocketleague"}
FLATPAK_APPS = {"com.heroicgameslauncher.hgl", "info.cemu.cemu",
                "org.dolphinemu.dolphin-emu"}

def log(*a): print("dan-gaming-fah-gate:", *a, flush=True)

def gaming_running():
    me = str(os.getpid())
    for pid in os.listdir("/proc"):
        if not pid.isdigit() or pid == me:
            continue
        try:
            with open(f"/proc/{pid}/cmdline", "rb") as f:
                argv = [a.decode("utf-8", "ignore") for a in f.read().split(b"\0") if a]
        except OSError:
            continue
        if not argv:
            continue
        exe = os.path.basename(argv[0].replace("\\", "/")).lower()
        if exe in GAMING_EXE:
            return " ".join(argv)[:160]
        if exe in ("flatpak", "bwrap") and any(a.lower() in FLATPAK_APPS for a in argv[1:]):
            return " ".join(argv)[:160]
        # Wine/Proton: game exe appears as an argument, basename must match exactly
        if any(os.path.basename(a.replace("\\", "/")).lower() == "rocketleague.exe"
               for a in argv[1:]):
            return " ".join(argv)[:160]
    return None

def fahctl(*args):
    return subprocess.run(["fahctl", *args], capture_output=True, text=True, timeout=20)

def fah_paused():
    try:
        return bool(json.loads(fahctl("state").stdout)["groups"][""]["config"]["paused"])
    except Exception:
        return None

def other_gate_claims():
    now = time.time() * 1000
    for path in OTHER_GATES:
        try:
            s = json.load(open(path))
            if s.get("paused_by_us") and float(s.get("deadline") or 0) > now:
                return path
        except Exception:
            pass
    return None

def save(paused_by_us, gaming):
    os.makedirs(os.path.dirname(STATE), exist_ok=True)
    tmp = STATE + ".tmp"
    with open(tmp, "w") as f:
        json.dump({"paused_by_us": paused_by_us, "gaming": gaming,
                   "updated": int(time.time())}, f)
    os.replace(tmp, STATE)

def load():
    try:
        return bool(json.load(open(STATE)).get("paused_by_us"))
    except Exception:
        return False

def main():
    paused_by_us = load()  # survive watcher restart mid-game
    gaming = False
    quiet = 0
    log("watching for Heroic/Rocket League/Cemu/Dolphin; FAH is gap-filler")
    while True:
        hit = gaming_running()
        if hit:
            quiet = 0
            if not gaming:
                gaming = True
                log("gaming launched:", hit)
            if fah_paused() is False:
                fahctl("pause")
                paused_by_us = True
                log("FAH paused for gaming")
            save(paused_by_us, True)
        elif gaming:
            quiet += 1
            if quiet >= QUIT_POLLS:
                gaming = False
                quiet = 0
                log("all gaming processes quit")
                if paused_by_us:
                    other = other_gate_claims()
                    if other:
                        log("another gate claims the pause; leaving resume to", other)
                    else:
                        fahctl("fold")
                        log("FAH resumed")
                    paused_by_us = False
                save(False, False)
        elif paused_by_us:
            # Restarted after a game already quit (or false claim): resume
            # unless another gate owns the pause.
            if not other_gate_claims():
                fahctl("fold")
                log("FAH resumed (no gaming process at watcher start)")
            paused_by_us = False
            save(False, False)
        time.sleep(POLL)

if __name__ == "__main__":
    main()
