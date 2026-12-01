#!/usr/bin/env python3
"""BTN-FMT-02: check only the five versioned F sprites and three F masters.

Read-only. Reuse the frozen #163 generator and approved report; independently
reconstruct ABANDON from the exact original PO, never from PR #150.
"""
from pathlib import Path
import hashlib
import io
import json
import runpy

from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
CAT = ROOT / "assets/boutons"
STUDY_REL = "draft/etudes/boutons_format_uniforme/"
STUDY = ROOT / STUDY_REL
GO = "https://github.com/Kharn27/ESP32-OTA-Battleship/pull/165#issuecomment-7010605602"
DEVICE = "ON_DEVICE_UNVERIFIED"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def read_image(data, dimensions, label):
    with Image.open(io.BytesIO(data)) as img:
        img.load()
        require(img.format == "PNG" and img.mode == "RGBA" and img.size == dimensions,
                f"{label}: expected RGBA PNG {dimensions}")
        alpha = img.getchannel("A").histogram()
        require(alpha[0] > 0 and sum(alpha[1:255]) > 0,
                f"{label}: expected real transparency")
        return img.copy()


def check_entry(entries, name, filename, data, dimensions, source, master=False):
    key = "boutons." + name
    require(key in entries, f"missing F catalog ID: {key}")
    entry = entries[key]
    path = CAT / filename
    require(entry["path"] == path.relative_to(ROOT).as_posix(), f"{key}: path")
    require(entry["dimensions"] == list(dimensions), f"{key}: dimensions")
    require(entry["sha256"] == sha(data), f"{key}: approved SHA-256")
    require(entry["source_ref"] == source and entry["po_validation_ref"] == GO,
            f"{key}: provenance/GO")
    require(entry["device_status"] in (DEVICE, "ON_DEVICE_VERIFIED"), f"{key}: device status")
    require((entry.get("usage") == "HD_MASTER_NOT_RUNTIME") == master,
            f"{key}: usage")
    actual = path.read_bytes()
    require(actual == data, f"{key}: bytes differ from source")
    read_image(actual, dimensions, key)
    print(f"BTN_FMT_02_FILE_OK {key} {dimensions[0]}x{dimensions[1]} sha256={sha(actual)}")


def main():
    gen = runpy.run_path(str(STUDY / "generate.py"))
    outputs, report_bytes, _, _ = gen["build"](ROOT)
    require((STUDY / "rapport.json").read_bytes() == report_bytes,
            "BTN-FMT-01 report reproduction")
    for rel, data in outputs.items():
        require((STUDY / rel).read_bytes() == data, f"BTN-FMT-01 reproduction: {rel}")
    require(len(outputs) == 20, "expected 20 frozen study outputs")
    print("BTN_FMT_01_REPRODUCTION_OK 20 PNG and report byte-for-byte")
    manifest = json.loads((ROOT / "assets/manifest.json").read_text(encoding="utf-8"))
    entries = {item["id"]: item for item in manifest["assets"]}
    require(len(entries) == len(manifest["assets"]), "duplicate IDs")

    for name in ("jouer", "palmares", "attaquer_on", "attaquer_off", "abandon"):
        filename = f"{name}_f_140x35_RGBA.png"
        source = f"exports/{filename}"
        check_entry(entries, name.replace("_", ".") + ".f.140x35", filename,
                    outputs[source], (140, 35), STUDY_REL + source)

    for name, dimensions in (("jouer", (1108, 277)), ("palmares", (1164, 291))):
        filename = f"{name}_f_recompose_HD_{dimensions[0]}x{dimensions[1]}_RGBA.png"
        source = f"maitres/{filename}"
        check_entry(entries, name + ".f.master", filename, outputs[source],
                    dimensions, STUDY_REL + source, master=True)

    original = (ROOT / "draft/Bouton_Abandon.png").read_bytes()
    require(sha(original) == "1b7c026a5ebcf7283de9ce93bf740fab350aa4aaf22da80641c34fe421c8719f",
            "ABANDON original SHA-256")
    master = read_image(original, (2172, 724), "ABANDON original").crop(gen["CROP_ABANDON"])
    master_bytes = gen["png"](master)
    check_entry(entries, "abandon.f.master", "abandon_f_master_2124x531_RGBA.png",
                master_bytes, (2124, 531), "draft/Bouton_Abandon.png", master=True)
    require(gen["png"](gen["premul_resize"](master, (140, 35))) ==
            outputs["exports/abandon_f_140x35_RGBA.png"],
            "ABANDON master must reproduce approved export")
    print("BTN_FMT_02_ABANDON_MASTER_REPRODUCED_FROM_PO")
    for name in ("famille_f_sombre_clair", "gabarit_contexte",
                 "comparatif_sombre", "comparatif_clair"):
        with Image.open(io.BytesIO(outputs[f"preuves/{name}_320x240.png"])) as im:
            require(im.size == (320, 240) and im.mode == "RGBA", name)
    print("BTN_FMT_02_OK 5 sprites RGBA 140x35; 3 HD masters; 4 native 320x240 proofs")


if __name__ == "__main__":
    main()
