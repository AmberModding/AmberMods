# AmberMods

[![build](https://github.com/AmberModding/AmberMods/actions/workflows/build.yml/badge.svg)](https://github.com/AmberModding/AmberMods/actions/workflows/build.yml)

Built-in mods of [AmberCore](https://github.com/AmberModding/AmberCore), the mod loader for ARK: Survival Evolved Mobile 2.0.29.

| Mod | Description |
|---|---|
| `arkml.ui` | UI library for other mods: windows, settings, HUD drawing |
| `arkml.modmenu` | The MODS screen: enable, remove and view mods |
| `arkml.i18n` | Languages and translations |

## Building

Requires CMake 3.18+, Ninja, Python 3 and Android NDK r27.

```sh
git clone --recursive https://github.com/AmberModding/AmberMods.git
cd AmberMods
cmake -B build -G Ninja \
  -DCMAKE_TOOLCHAIN_FILE=$ANDROID_NDK_HOME/build/cmake/android.toolchain.cmake \
  -DANDROID_ABI=arm64-v8a -DANDROID_PLATFORM=android-24 -DCMAKE_BUILD_TYPE=Release
cmake --build build
python tools/package.py
```

Copy the folders from `dist/mods` to `ArkMods` on the device.

Every folder in `mods` is also a CMake project of its own.

## License

[GPL-3.0](LICENSE)
