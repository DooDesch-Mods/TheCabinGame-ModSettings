# CabinModSettings

> 🛟 **Need help or found a bug?** Get support at [support.doodesch.de/modsettings](https://support.doodesch.de/modsettings).

[![Discord](https://mods.doodesch.de/img/badge.png)](https://mods.doodesch.de)

Adds a **Mods** card to the main menu. Flip it to open **Settings** or **Info**.

Settings opens a separate window with a selector for each supported installed mod and **Apply**, **Cancel** and **Defaults**. Each mod keeps its own preferences. Info opens a separate window with installed mods, their actual versions and HTTPS support links where supplied. Missing information is shown as unavailable.

## Install

1. Close the game and install [UE4SS for the cabin game](https://www.nexusmods.com/thecabingame/mods/4).
2. Copy `Mods/CabinModSettings` from the ZIP into `the_cabin_game/Binaries/Win64/ue4ss/Mods`.
3. Copy the three files from the archive's `the_cabin_game/Content/Paks/~mods` folder (`CabinModSettings_P.pak`, `CabinModSettings_P.utoc`, `CabinModSettings_P.ucas`) into `the_cabin_game/Content/Paks/~mods` in your game folder. Create the `~mods` folder if it does not exist. These files do not go into `ue4ss/Mods`; without them the Mods card does not appear in the main menu.

CabinModSettings is optional for the individual mods. FastTurns and ShortEvents settings take effect next round and are controlled by the host. FastTurns requires its Lua and overlay on every participating client. Other settings are local. Multiplayer acceptance is pending.

## Remove

Close the game and remove this mod's folder and its named files from `Content/Paks/~mods`. Back up `Scripts/settings.dat` first to keep your preferences.

By DooDesch.

## Community

[![DooDesch Mods on Discord](https://mods.doodesch.de/img/card.png)](https://mods.doodesch.de)

Join the DooDesch Mods Discord: update pings, polls on what comes next, and playtests of new mods.

Thank you to everyone who has endorsed Mod Settings. I make these mods in my free time, and it really makes my day.
