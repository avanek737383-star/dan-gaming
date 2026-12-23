# Dan PC Gaming Rig

Dan PC (Fedora 45, i7-4770, 12 GB, GTX 1050 2 GB) as a gaming rig:
Heroic Games Launcher (Epic) for Rocket League with a controller, and
Cemu (Wii U) native Linux — better than a slow Switch, running on Dan
hardware with games optionally streamed from the ONETB/ONEFIVE mounts
instead of stored locally.

FAH flow (Andrew, Dec 22 2026): FAH folds in the background -> a game
launches (Heroic / Rocket League / Cemu) -> FAH pauses -> ALL gaming
processes quit -> FAH resumes automatically. No manual toggles, no
start/stop controls. Implemented by fah-gaming-gate.py as a systemd
user service; same claim pattern as the Scam Defense Dashboard gate.

Desktop shortcuts: Heroic + Cemu in ~/Desktop, app grid, and dock
favorites. Rocket League installs through Heroic after Andrew signs
into Epic himself (~20 GB, 444 GB free at setup).
