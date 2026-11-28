## Architecture

The source datapack is located `src/`. It and the mod version are build by `build.py`. The mod version is build with the files of `wrapper/` and metadata provided by `meta.yaml`.

To build use Beet (Python 3.14+ required):
```sh
pip install -r requirements.txt
beet build
```
All datapack and mod artifacts are to be found in `build/`.

## 26.3 Support TODO

- 1.21.11 (overlay_1_21_11, pack formats 89-100)
    - ✅ Biome effects -> environment attributes
    - ✅ dimension type attributes & timelines (25w45a)
- 26.1 / 26.2 (overlay_26_1, pack formats 101-120)
    - ✅ dimension type default_clock (26.1 Snapshot 3) & has_ender_dragon_fight (26.1 Snapshot 6)
    - ✅ mushroom configured features renamed (patch_* -> *)
    - ✅ disk state_provider modernized (simple_state_provider) for water_to_lava
    - ✅ placed features (glowstone cave/mountain, basalt_pillar, fungi fluid filters)

- 26.3
    - ✅ density function field renamings
    - ✅ removed/renamed types
    - ✅ carver format changes
    - ✅ feature folder renamed
    - ✅ feature types renamed
    - ✅ noise settings changes
    - ✅ modernized placed features (glowstone separated underground/surface, basalt_pillar, vines, fire predicate filters, fungi fluid filters)
    - ✅ material_rule for Nether (adapted sea level 64, removed bedrock roof)
    - ✅ native Nether lava without water hack (default_fluid lava, removed water aquifers)
    - ✅ 1.20 - 1.21.9 backwards compatibility: inlined density functions in noise_settings to avoid unbound registry errors