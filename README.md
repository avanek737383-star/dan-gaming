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

## Cemu Wii U library v1.1.0 (Dec 22, 2026)

Games stream from ONETB (`/mnt/onetb/19. WiiU stuf/Cemu Library`, Cemu
game path); Dan-local holds only mlc01, shader cache, config and keys.txt
in the flatpak data dir. A scoped flatpak override grants Cemu write
access to the Library folder only.

- Six .wux titles extracted from their ONETB zips: New Super Mario Bros. U,
  New Super Luigi U, Wind Waker HD, Super Mario 3D World, Super Mario
  Maker, Terraria.
- Breath of the Wild .wua (base + update v208 + DLC) moved into the Library.
- Mario Kart 8: base + update v64 + DLC merged into one
  `MARIO KART 8 (US) (v64).wua` via Cemu Title Manager; save imported to
  mlc. Verified launching to the title screen (Ver. 4.1) streamed from
  ONETB, Vulkan on the GTX 1050.
- Super Smash Bros Wii U .wua is incomplete (final 4.3 GB are zeros) and
  does not parse; it needs a fresh copy. All other titles verified in the
  Cemu game list (8 games, 2 updates, 2 DLCs in Title Manager).
