#!/usr/bin/env python3
"""Detection tests: shells mentioning games must not trip the gate."""
import importlib.util, os, subprocess, sys, time
spec = importlib.util.spec_from_file_location(
    "gate", os.path.expanduser("~/dan-gaming/fah-gaming-gate.py"))
gate = importlib.util.module_from_spec(spec); spec.loader.exec_module(gate)

# 1. A shell merely mentioning the app id is not gaming.
p = subprocess.Popen(["bash", "-c", "sleep 5 # com.heroicgameslauncher.hgl Cemu RocketLeague.exe"])
time.sleep(0.5)
assert gate.gaming_running() is None, "shell mention tripped gate"
p.terminate(); p.wait()

# 2. An executable named heroic-run is gaming.
os.symlink("/usr/bin/sleep", "/tmp/heroic-run-test") if not os.path.exists("/tmp/heroic-run-test") else None
pass  # /tmp/heroic-run symlink from manual verification
p = subprocess.Popen(["/tmp/heroic-run", "5"])
time.sleep(0.5)
assert gate.gaming_running(), "heroic-run not detected"
p.terminate(); p.wait()
print("2/2 detection tests pass")
