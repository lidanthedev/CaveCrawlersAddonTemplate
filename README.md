# CaveCrawlers Addon Template

A starter Paper plugin that extends [CaveCrawlers](https://github.com/lidanthedev/CaveCrawlers).
It registers one example ability, `MYADDON_SPARK`.

## Use this template

1. Click **Use this template** on GitHub, or clone the repository.
2. Rename the project:
   - `rootProject.name` in `settings.gradle.kts`
   - `group` in `build.gradle.kts`
   - the `com.example.myaddon` package folder and `MyAddon` class
   - `name` and `main` in `src/main/resources/plugin.yml`
3. Set the CaveCrawlers version in `build.gradle.kts` to the release on your server
   (see [JitPack](https://jitpack.io/#lidanthedev/CaveCrawlers)).

## Build

```sh
./gradlew build
```

On Windows, run `gradlew.bat build`. Put the jar from `build/libs/` in your server's `plugins/` folder next to
CaveCrawlers and its required plugins, then restart.

## Try the example ability

```text
/cc item create SPARK_WAND BLAZE_ROD
/cc item edit ability MYADDON_SPARK
```

Hold the wand and right-click.

## Learn more

- [Creating an addon](https://github.com/lidanthedev/CaveCrawlers/blob/master/docs/creating-an-addon.md)
- [Addon events](https://github.com/lidanthedev/CaveCrawlers/blob/master/docs/addon-events.md)
- Examples: [GriffinAddon](https://github.com/lidanthedev/GriffinAddon),
  [DungeonCrawlers](https://github.com/lidanthedev/DungeonCrawlers)
