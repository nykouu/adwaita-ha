# Adwaita for Home Assistant

GNOME's Adwaita look for Home Assistant, in light and dark, with a GNOME quick
settings style for tile cards. Also brings the 55 palettes of
[Flamingo](https://github.com/nykouu/flamingo) as 34 themes, such as Catppuccin,
Nord and Gruvbox. Matching light and dark palettes share one theme that follows
the system setting.

![Adwaita, light](docs/light.png)
![Adwaita, dark](docs/dark.png)

## Install

You need Home Assistant 2026.12 or newer, and
[card-mod](https://github.com/thomasloven/lovelace-card-mod) for the card,
header and sidebar styles.

1. In the Marketplace (HACS), open **Custom repositories** from the menu.
2. Add `https://github.com/nykouu/adwaita-ha` as an **Integration**.
3. Download **Adwaita** and restart Home Assistant.
4. Go to **Settings › Devices & services › Add integration** and add
   **Adwaita**. Leave Flamingo's themes out here if you only want Adwaita.
5. Reload the page, then choose a theme in your profile.

There is nothing to add to `configuration.yaml`. If you installed these themes
by hand before, remove those theme files and the `adwaita.js` line first:
themes in `configuration.yaml` win over the ones added here.

Without HACS, copy `custom_components/adwaita` into the `custom_components`
folder of your configuration, then start at step 4 after a restart.

## Quick toggles

![Quick toggles](docs/quick-toggles.png)

Any tile card becomes a GNOME quick settings toggle with one line:

```yaml
type: tile
entity: light.living_room
card_mod:
  class: quick
```

Pressing the pill toggles the device and the arrow opens its dialog. For a pill
without the arrow, use `class: quick no-arrow`. Devices that Home Assistant does
not toggle from their icon, such as locks and covers, open their dialog from the
whole pill; set `icon_tap_action` on the card to change that. Quick toggles are
meant for tiles without extra features such as a brightness slider.

## Accent color

![Catppuccin Mocha with the Mauve accent](docs/catppuccin.png)

Pick one in your profile, under Theme › Custom colors › **Primary color**. It
works with every theme here. **Reset colors** goes back to the theme's own
accent. Home Assistant may shift the brightness of what you pick.

Until you pick, the box shows Home Assistant's blue rather than the theme's
accent. **Accent color** is Home Assistant's own second color; leave it alone
and it follows the primary color.

[docs/accents.md](docs/accents.md) lists the named accents of each palette.

## Media players and thermostats

The media card shows the cover, title and playback buttons. Turning off,
grouping and browsing are in its dialog, behind the three dots. Home Assistant's
media card has no volume slider. For one, use a tile:

```yaml
type: tile
entity: media_player.kitchen
show_entity_picture: true
features:
  - type: media-player-playback
  - type: media-player-volume-slider
```

Thermostats show their modes by name when there are up to four, and as icons
when there are more. Choose which to show with `hvac_modes` in the card's
climate mode feature.

## Development

- `tools/cards.yaml`: the card-mod styles
- `tools/build.py path/to/flamingo`: writes `custom_components/adwaita/themes/`
  from those styles and Flamingo's palettes
- `custom_components/adwaita/frontend/adwaita.js`: fonts, the default accent and
  the parts neither themes nor card-mod can reach

Raise `version` in `manifest.json` with every change to the frontend folder:
it is part of the files' address, so browsers fetch the new ones.

Tested on Home Assistant 2026.12.3 with card-mod 4.2.1 in Chromium.

## License and credits

[GPL-3.0](LICENSE). Values from
[libadwaita](https://gitlab.gnome.org/GNOME/libadwaita). Palettes from
[Rewaita](https://github.com/SwordPuffin/Rewaita) (GPL-3.0),
[Zorin OS](https://github.com/ZorinOS/zorin-desktop-themes) (GPL-2.0),
[Yaru](https://github.com/ubuntu/yaru) (GPL-3.0) and
[Everblush](https://github.com/Everblush/everblush) (MIT), through Flamingo; see
its `CREDITS.md`. Adwaita Sans and Mono are under the SIL Open Font License 1.1
(`custom_components/adwaita/frontend/FONTS-LICENSE.txt`).
Not affiliated with GNOME or Home Assistant.
