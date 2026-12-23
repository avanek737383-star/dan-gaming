# Cemu audio on Dan (fixed Dec 22, 2026)

**The HP 32 QHD monitor has NO built-in speakers.** Audio must flow
through the built-in analog output / internal speaker
(PipeWire sink 60, `alsa_output.pci-0000_00_1b.0.analog-stereo`,
vol 0.87). Do NOT set the HDMI sink (59, GP107GL) as default — it is
a dead end with nothing to hear. Headphones on the analog jack also
work through the same sink.

## What was wrong

Andrew, Dec 22 2026 9:22 PM EST: all Cemu audio "not able to be
enabled", and Cemu segfaulted (signal 11) adjusting audio settings
during Mario Kart 8. Diagnosis:

- Flatpak permissions were fine: `sockets=pulseaudio` present, Cubeb
  clients registered with PipeWire.
- `settings.xml` Audio section was sane: api=3 (Cubeb), TV stereo,
  volumes 100 — but `<TVDevice>`/`<PadDevice>` were EMPTY.
- With empty device fields Cemu created NO audio stream at all
  (verified: MK8 running, zero sink-inputs, all sinks SUSPENDED).
- One headless MK8 launch with HDMI as system default + empty device
  fields segfaulted ~25 s after title start, same signature as
  Andrew's crash. Changing audio settings mid-game is also a known
  Cubeb reinit crash path — set audio with Cemu closed.

## The fix

In `~/.var/app/info.cemu.Cemu/config/Cemu/settings.xml` (backup
`settings.xml.bak-20261222-2123-audiofix` beside it), set explicit
devices:

```xml
<TVDevice>alsa_output.pci-0000_00_1b.0.analog-stereo</TVDevice>
<PadDevice>alsa_output.pci-0000_00_1b.0.analog-stereo</PadDevice>
```

System default sink stays 60 Built-in Audio Analog Stereo.

## Verified Dec 22, 2026 ~9:34 PM EST

Headless Xvfb MK8 launch from ONETB .wua: two "Cemu Cubeb" sink-inputs
(TV + Pad) on sink 60, uncorked, sink RUNNING, no crash past the
previous segfault window, settings persisted after exit. Andrew's
live listen is the final verdict.
