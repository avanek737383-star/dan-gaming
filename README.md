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

## Cemu Wii U library v1.1.1 (Dec 22, 2026)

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
- Super Smash Bros. for Wii U: the broken .wua (final 4.3 GB were zeros)
  was replaced Dec 22, 2026 evening with the good ONEFIVE copy
  (14,363,867,696 bytes; SHA-256
  049f362495ebeed58d896bd8d989a8d983b2612c67a3ac62e00182a1d163bb09,
  matching on both sides). Cemu 2.6 on Dan mounted base v16 + update v304
  + DLC v96 and loaded title 00050000-10144f00 (US), running over 70 s
  under Xvfb with no crash; the screenshot was blank, so there is no visual
  title-screen proof yet — Andrew's controller test is the verdict.
- The Library held 9 titles streaming from ONETB after Dec 22, 2026.
- Captain Toad: Treasure Tracker (USA) (Rev 1) .wux added Dec 24, 2026
  (v1.2.3) from Andrew's Mac Downloads — .wux needs no conversion, Cemu
  reads it directly like the other six .wux titles. Copied hash-verified
  (2,633,465,856 bytes, SHA-256
  ba68a9a3d034f63bb786fe1a6ede4dd849edb49295a19b5c12df1a8382c3db10)
  to ONETB Cemu Library and ONEFIVE Cemu Library; Downloads copy deleted
  after verification. Cemu 2.6 headless on Dan mounted and loaded title
  00050000-10180600 (US), ran 75 s with no crash. Library now 10 titles.

## Rocket League settings profile v1.1.2 (Dec 22, 2026)

Sane pre-launch profile in TASystemSettings.ini after a mid-game
settings crank swap-thrashed the 12 GB box into a force-power:
1080p fullscreen, FXAA (PostProcessAAType=3), shadows/bloom on,
motion blur/DoF/AO/light shafts/lens flares/translucent arena
shaders off, anisotropy 8, 120 FPS cap, texture groups capped
1024. Full profile: ROCKET-LEAGUE-SETTINGS.md.

## Dolphin (v1.2.0, Dec 22, 2026)
- Dolphin Emulator flatpak `org.DolphinEmu.dolphin-emu` (system) on Dan; Desktop shortcut + GNOME dock favorite like Heroic/Cemu.
- Game path streams from ONETB `/mnt/onetb/07. Wii ISOs` (16 Wii games; no copy to Dan). Flatpak override grants that folder read-only; sandbox already has `pulseaudio` socket + `devices=all` (audio/controller from first launch).
- Pre-seeded config: Vulkan backend, Cubeb audio at 100%.
- FAH gate watches Dolphin (`dolphin-emu`/`dolphin-emu-wrapper`/flatpak id) like Heroic/Rocket League/Cemu: folding pauses while gaming, resumes when all gaming processes quit.
- Gate fix: real Cemu exe is Cemu_relwithdebinfo, now in watch set — FAH correctly yields during Cemu.

## Cemu audio fix v1.2.1 (Dec 22, 2026)

HP monitor has no speakers — audio goes through built-in analog /
internal speaker (sink 60), never HDMI default. Cemu needed explicit
`TVDevice`/`PadDevice` in settings.xml; empty fields meant no audio
stream at all. See CEMU-AUDIO.md.

## Wii NAND restore v1.2.2 (Dec 22, 2026)

BootMii NAND backup found on both drives at
`23. driveRootFilez/Wii Nand.bin` (553,649,152 bytes / 528 MiB,
SHA-256 eb8a443e59cea762902268602f759550382ec9d01c791c0a5825ade6064e1a30,
identical ONEFIVE/ONETB). Imported into Dolphin on Dan via
Tools > Manage NAND > Import BootMii NAND Backup (Xvfb + openbox,
D-Bus portal disabled so Qt file dialog maps). Empty Wii folder
backed up first (Wii.bak-empty-20261222-213537). Result: Wii folder
3.1 MB -> 377 MB, System Menu 4.3U loadable, channels + saves present
(e.g. Brawl save RSBE). Staging copy deleted after import.
