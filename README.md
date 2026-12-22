# Adwaita for Home Assistant

GNOME's Adwaita look for Home Assistant, in light and dark, with a GNOME quick
settings style for tile cards. Also brings the 55 palettes of
[Flamingo](https://github.com/nykouu/flamingo) as 34 themes, such as Catppuccin,
Nord and Gruvbox. Matching light and dark palettes share one theme that follows
the system setting.

![Adwaita, light](https://raw.githubusercontent.com/nykouu/adwaita-ha/main/docs/light.png)
![Adwaita, dark](https://raw.githubusercontent.com/nykouu/adwaita-ha/main/docs/dark.png)

## Install

You need Home Assistant 2026.12 or newer, and
[card-mod](https://github.com/thomasloven/lovelace-card-mod) for the card,
header and sidebar styles.

<!-- ha-marketplace:exclude-start -->

[![Open this repository in the Marketplace of your Home Assistant.](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=nykouu&repository=adwaita-ha&category=integration)

1. Press the button above. Or go to **Settings › Marketplace**, select **Add
   from link** and enter `https://github.com/nykouu/adwaita-ha`. If it asks for
   the type, choose **Integration**.
2. Home Assistant may ask you to connect GitHub first. It needs that to add
   repositories that are not in its catalog.
3. Open **Adwaita** in the Marketplace and install it.

<!-- ha-marketplace:exclude-end -->

Once it is installed:

1. Restart Home Assistant if it asks you to.
2. Go to **Settings › Devices & services › Add integration** and add
   **Adwaita**. Leave Flamingo's themes out here if you only want Adwaita.
3. Reload the page, then choose a theme in your profile.

After an update, restart Home Assistant and reload the page.

There is nothing to add to `configuration.yaml`. If you installed these themes
by hand before, remove those theme files and the `adwaita.js` line first:
themes in `configuration.yaml` win over the ones added here.

<!-- ha-marketplace:exclude-start -->

Without the Marketplace, copy `custom_components/adwaita` into the
`custom_components` folder of your configuration and restart Home Assistant.

<!-- ha-marketplace:exclude-end -->

## Quick toggles

![Quick toggles](https://raw.githubusercontent.com/nykouu/adwaita-ha/main/docs/quick-toggles.png)

Any tile card becomes a GNOME quick settings toggle with one line:

```yaml
type: tile
entity: light.living_room
card_mod:
  class: quick
```

- **The pill** toggles the device: lights, switches, fans, media players,
  thermostats, curtains and blinds, if they can be turned on and off or opened
  and closed.
- **The arrow** opens the device's details. For a pill without it, use
  `class: quick no-arrow`.

Locks, alarms, garage doors, doors and gates open their details from the whole
pill, so a stray press cannot open them. To let one toggle anyway:

```yaml
type: tile
entity: cover.garage_door
icon_tap_action:
  action: toggle
card_mod:
  class: quick
```

`icon_tap_action` also sets any other action for the pill. Quick toggles are
meant for tiles without extra features such as a brightness slider.

## Accent color

![Catppuccin Mocha with the Mauve accent](https://raw.githubusercontent.com/nykouu/adwaita-ha/main/docs/catppuccin.png)

Pick one in your profile, under Theme › Custom colors › **Primary color**. It
works with every theme here. **Reset colors** goes back to the theme's own
accent. Home Assistant may shift the brightness of what you pick.

Until you pick, the box shows Home Assistant's blue rather than the theme's
accent. **Accent color** is Home Assistant's own second color; leave it alone
and it follows the primary color.

[docs/accents.md](https://github.com/nykouu/adwaita-ha/blob/main/docs/accents.md) lists the named accents of each palette.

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

<!-- ha-marketplace:exclude-start -->

## Development

- `tools/cards.yaml`: the card-mod styles
- `tools/build.py path/to/flamingo`: writes `custom_components/adwaita/themes/`
  from those styles and Flamingo's palettes
- `custom_components/adwaita/frontend/adwaita.js`: fonts, the default accent,
  what quick toggles toggle, and the parts neither themes nor card-mod can reach

Raise `version` in `manifest.json` with every change to the frontend folder:
it is part of the files' address, so browsers fetch the new ones.

For a release, tag it with the `version` of `manifest.json`, such as `v1.0.1`:
the Marketplace shows the tag of the latest GitHub release.

Tested on Home Assistant 2026.12.3 with card-mod 4.2.1 in Chromium.

<!-- ha-marketplace:exclude-end -->

## License and credits

[GPL-3.0](https://github.com/nykouu/adwaita-ha/blob/main/LICENSE). Values from
[libadwaita](https://gitlab.gnome.org/GNOME/libadwaita). Palettes from
[Rewaita](https://github.com/SwordPuffin/Rewaita) (GPL-3.0),
[Zorin OS](https://github.com/ZorinOS/zorin-desktop-themes) (GPL-2.0),
[Yaru](https://github.com/ubuntu/yaru) (GPL-3.0) and
[Everblush](https://github.com/Everblush/everblush) (MIT), through Flamingo; see
its `CREDITS.md`. Adwaita Sans and Mono are under the SIL Open Font License 1.1
(`custom_components/adwaita/frontend/FONTS-LICENSE.txt`).
Not affiliated with GNOME or Home Assistant.
