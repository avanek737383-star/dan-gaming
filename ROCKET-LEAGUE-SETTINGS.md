# Rocket League settings profile (Dan PC)

Set Dec 22, 2026 evening after a swap-thrash freeze: Andrew cranked
settings mid-game on 12 GB RAM, the box thrashed (SSH stopped answering)
and needed a force-power. Profile applied pre-launch in
TASystemSettings.ini [SystemSettings] (backup beside it:
TASystemSettings.ini.bak-20261222-2115-preprofile). RAM is the
bottleneck, not the GTX 1050 (31% GPU / 1.2 GB VRAM at the freeze).

- 1920x1080 fullscreen, ScreenPercentage 100 (was 85)
- FXAA via PostProcessAAType=3 (UE3 presets 1-6 low..very high;
  MLAA/TemporalAA/MSAA off)
- Dynamic shadows on, bloom on, high-quality materials on, DetailMode 2
- Motion blur, depth of field, ambient occlusion, light shafts, lens
  flares, radial blur, fog volumes, translucent arena shaders: OFF
- MaxAnisotropy 8, CustomFPS 120 cap, VSync off
- Base TEXTUREGROUP MaxLODSize capped 1024 (was 2048/4096) to cut
  texture RAM churn

Before the freeze this rig ran 85-90 FPS at 1080p in training.
Andrew live test is the verdict. Do not crank settings mid-game;
change, quit, relaunch.
