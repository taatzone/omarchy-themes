# Omarchy themes

Themes for the [Omarchy](https://omarchy.org) desktop, by [taatzone](https://taatzone.com).

## Blueprint

A drafting table for your desktop, in two versions.

**Blueprint Night**: white ink on blueprint paper, with an orange pencil.

![Blueprint Night](blueprint-night/preview.png)

**Blueprint Day**: blue ink on white paper, with a red pencil.

![Blueprint Day](blueprint-day/preview.png)

Each has four wallpapers at 2560×1440: a wordmark, a laptop taken apart, a sheet of figures, and a blank sheet for when you want quiet.

| | |
|---|---|
| ![A laptop taken apart, layer by layer](blueprint-night/backgrounds/2-laptop.png) | ![Twelve small drawings](blueprint-night/backgrounds/3-figures.png) |
| ![A blank blueprint sheet](blueprint-night/backgrounds/4-blank.png) | ![The taatzone wordmark](blueprint-night/backgrounds/1-taatzone.png) |

## Install

This repo holds more than one theme, so copy them in rather than using `omarchy theme install`:

```bash
git clone --depth 1 https://github.com/taatzone/omarchy-themes.git ~/omarchy-themes
cp -r ~/omarchy-themes/blueprint-* ~/.config/omarchy/themes/
omarchy theme set "Blueprint Night"
```

For the light one, use `omarchy theme set "Blueprint Day"`. Both also show up in Omarchy's theme menu.

To update, run `git -C ~/omarchy-themes pull`, then the last two lines again. To remove them, switch to another theme and delete the two `blueprint-` folders from `~/.config/omarchy/themes/`.

## What's inside

Only colors and pictures. Each theme is one `colors.toml`, which Omarchy uses to color your terminal, editor, bar and the rest, plus its wallpapers. Nothing in the theme folders runs code.

The wallpapers are drawn by the code in `scripts/`. You don't need it to use the themes.

MIT licensed.
