#!/usr/bin/env python3
"""Inventory possible local zh -> en resources. No text input or translation."""
import json
import os
from pathlib import Path
import platform
import plistlib
import shutil
import sys


def mac_resources(system=Path("/System/Library")):
    assets = system / "AssetsV2"
    translation = assets / "com_apple_MobileAsset_UAF_Translation_Assets"
    nets = {p.name for p in translation.glob("*/*.asset/AssetData/MT/*.espresso.net")}
    markers = sorted(nets.intersection({
        "encoder.espresso.net", "decoder_en.espresso.net", "decoder_zh.espresso.net",
        "input_en.espresso.net", "input_zh.espresso.net",
    }))
    return {
        "apple_translation_framework": (system / "Frameworks/Translation.framework").is_dir(),
        "translation_network_files": markers,
    }


def dictionary_inventory(roots):
    names = set()
    for root in roots:
        for entry in root.glob("*.dictionary"):
            try:
                info = plistlib.loads((entry / "Contents/Info.plist").read_bytes())
                if not isinstance(info, dict):
                    continue
                label = info.get("CFBundleDisplayName") or entry.stem
                desc = (entry.stem + " " + str(label)).lower()
                if (("chinese" in desc and "english" in desc) or "汉英" in desc
                        or "英汉" in desc or "漢英" in desc or "英漢" in desc):
                    if (entry / "Contents/Resources/Body.data").is_file():
                        names.add(str(label))
            except (OSError, ValueError, plistlib.InvalidFileException):
                continue
    return sorted(names)


def main():
    if len(sys.argv) > 1:
        sys.exit("Run without arguments. Do not pass manuscript text.")
    data = {"platform": platform.system()}
    home = Path.home()
    if platform.system() == "Darwin":
        data.update(mac_resources())
        base = Path("/System/Library/AssetsV2")
        roots = list(base.glob("*DictionaryServices*/*.asset/AssetData"))
        roots += [Path("/Library/Dictionaries"), home / "Library/Dictionaries",
                  Path("/System/Library/Dictionaries")]
        data["installed_bilingual_dictionaries"] = dictionary_inventory(roots)
        data["dictionary_app"] = Path("/System/Applications/Dictionary.app").is_dir()
        data["other_candidates"] = sorted({
            app.name for root in [Path("/Applications"), home / "Applications", Path("/System/Applications")]
            for app in root.glob("*.app")
            if any(t in app.name.lower() for t in
                   ("apertium", "translat", "翻译", "词典", "有道", "eudic", "deepl", "stardict", "goldendict"))
        })
    search = os.pathsep.join([os.environ.get("PATH", ""), "/opt/homebrew/bin", "/opt/local/bin", "/usr/local/bin"])
    data["commands"] = {cmd: loc for cmd in ("apertium", "lt-proc", "sdcv", "dict", "goldendict", "argos-translate")
                        if (loc := shutil.which(cmd, path=search))}
    data["apertium_zh_en_mode_candidates"] = sorted({
        str(f) for root in [Path("/opt/homebrew"), Path("/usr/local"), Path("/usr"), Path("/opt/local"),
                            home / ".local"] for f in (root / "share/apertium/modes").glob("*.mode")
        if f.stem.startswith(("zh-", "zho-", "cmn-", "zh_", "zho_", "cmn_"))
        and f.stem.endswith(("-en", "-eng", "_en", "_eng"))
    })
    data["scope"] = ("仅检查常见路径，未读取文稿或运行翻译。发现候选项不代表可用。"
                     "核实本地中译英的整个处理流程均为非神经、非大模型后方可使用。词典仅辅助人工查词。")
    print(json.dumps(data, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
