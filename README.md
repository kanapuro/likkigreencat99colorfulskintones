# 99 Colorful Skintones for aliens

This is my alien compatibility update for Likki Green Cat's 99 Unnatural Colorful Skintones in The Sims 4.

## History

| Milestone | Date |
| --- | --- |
| Alien tag fix recorded by Sims 4 Studio | February 5, 2024 |
| Copy added to my download folder | February 13, 2024 |
| Last marked compatible in my mod list | February 16, 2025 |
| Source archive rebuilt | December 27, 2026 |

The edit dates to [patch 1.104](https://forums.ea.com/discussions/the-sims-4-mods-and-custom-content-en/mod-and-cc-issues-discussion-and-support-1-104-jan-16-2024-game-update/9357548/replies/9357576). The last compatibility note falls in the [1.112 patch series](https://forums.ea.com/discussions/the-sims-4-mods-and-custom-content-en/re-broken-and-updated-sims-4-mods-and-cc-1-112-jan-14-2025-game-update/9357397). These dates come from the package and my notes. I didn't record the exact game builds.

## Build and install

Run `python build.py` with Python 3.10 or newer. No extra Python packages are needed. Copy `build/kanapuro_LikkiGreenCat_99_Colorful_Skintones.package` into your Mods folder and enable custom content. Use one copy of the set. Check the swatches on an alien in Create a Sim before using it in a current save.

## What's in the package

Each file in `resources/tones` is a binary tone definition. The matching textures live in `resources/textures` in the game's LRLE format. The builder checks that every tone points to an included texture. Keep the instance IDs in `index.json` intact when replacing resources.

The original Sims 4 Studio fix record is in [batch-fix.json](resources/batch-fix.json). All 99 definitions, 99 textures and that record matched the original after rebuilding and decompressing the package.
