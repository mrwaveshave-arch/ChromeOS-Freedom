#!/usr/bin/env python3
"""ChromeOS Freedom: a cautious, menu-driven Chromebook OS research helper.

This app does not flash firmware, partition disks, install an OS, or change a device.
It provides a curated model index, hardware questionnaire, general OS candidates,
and links to official documentation.
"""
from __future__ import annotations

import json
import os
import sys
import textwrap
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data"
PAGE_SIZE = 10

URLS = {
    "MrChromebox supported devices": "https://docs.mrchromebox.tech/docs/supported-devices.html",
    "MrChromebox getting started": "https://docs.mrchromebox.tech/docs/getting-started.html",
    "MrChromebox known issues": "https://docs.mrchromebox.tech/docs/known-issues.html",
    "MrChromebox firmware types": "https://docs.mrchromebox.tech/docs/firmware/types.html",
    "Chrultrabook compatibility": "https://chrultrabook.github.io/docs/",
    "Rufus": "https://rufus.ie/",
    "Debian downloads": "https://www.debian.org/distrib/",
    "Lubuntu downloads": "https://lubuntu.me/downloads/",
    "Linux Mint downloads": "https://linuxmint.com/download.php",
    "Fedora LXQt Spin": "https://fedoraproject.org/spins/lxqt/download/",
    "Fedora Workstation": "https://fedoraproject.org/workstation/download/",
}


def load_json(filename: str) -> Any:
    path = DATA_DIR / filename
    try:
        with path.open("r", encoding="utf-8") as handle:
            return json.load(handle)
    except (OSError, json.JSONDecodeError) as exc:
        print(f"\nCould not load {path}: {exc}")
        input("Press Enter to close...")
        raise SystemExit(1)


DEVICES = load_json("devices.json")["devices"]
OS_OPTIONS = load_json("os_catalog.json")


def clear_screen() -> None:
    os.system("cls" if os.name == "nt" else "clear")


def header(subtitle: str = "") -> None:
    clear_screen()
    print("=" * 66)
    print("  CHROMEOS FREEDOM")
    print("  A guided Chromebook compatibility research tool")
    if subtitle:
        print(f"\n  {subtitle}")
    print("=" * 66)


def pause() -> None:
    input("\nPress Enter to continue...")


def wrap(text: str, indent: str = "    ") -> None:
    print(textwrap.fill(text, width=76, initial_indent=indent, subsequent_indent=indent))


def paged_select(
    title: str,
    items: list[Any],
    label,
    page_size: int = PAGE_SIZE,
    searchable: bool = True,
) -> Any | None:
    """Return a chosen item, or None when the user goes back."""
    query = ""
    page = 0
    while True:
        visible = [
            item for item in items
            if not query or query.casefold() in label(item).casefold()
        ]
        pages = max(1, (len(visible) + page_size - 1) // page_size)
        page = min(page, pages - 1)
        start = page * page_size
        current = visible[start:start + page_size]

        header(title)
        if query:
            print(f"\n  Search: {query}")
        if not visible:
            print("\n  No matches. Press S to search again or 0 to go back.")
        else:
            print(f"\n  Page {page + 1} of {pages}  |  {len(visible)} result(s)\n")
            for number, item in enumerate(current, start=1):
                print(f"  [{number:>2}] {label(item)}")
        print("\n  [N] Next page   [P] Previous page", end="")
        if searchable:
            print("   [S] Search", end="")
        print("   [0] Back")
        choice = input("\n  Choose: ").strip()

        if choice == "0":
            return None
        if choice.lower() == "n":
            if page + 1 < pages:
                page += 1
            continue
        if choice.lower() == "p":
            page = max(0, page - 1)
            continue
        if searchable and choice.lower() == "s":
            query = input("  Search text (blank clears search): ").strip()
            page = 0
            continue
        if choice.isdigit():
            number = int(choice)
            if 1 <= number <= len(current):
                return current[number - 1]
        print("  That choice is not on this page.")
        pause()


def choose_value(title: str, options: list[tuple[str, Any]]) -> Any:
    rows = [{"label": name, "value": value} for name, value in options]
    selected = paged_select(title, rows, lambda row: row["label"], searchable=False)
    return None if selected is None else selected["value"]


def ask_free_text(prompt: str, allow_blank: bool = True) -> str:
    while True:
        value = input(prompt).strip()
        if value or allow_blank:
            return value
        print("Please enter a value, or type 'unknown'.")


def show_model_record(model: dict[str, Any]) -> None:
    print(f"\n  Manufacturer: {model['manufacturer']}")
    print(f"  Model family:  {model['model']}")
    print(f"  Board shown in reference list: {model.get('board', 'Not listed')}")
    print("\n  This is a catalog match, NOT proof that your exact Chromebook variant")
    print("  is supported. Confirm the board/HWID on the device and re-check the")
    print("  live official supported-devices page before making any firmware plans.")


def choose_device() -> tuple[str | None, str | None, dict[str, Any] | None]:
    manufacturers = sorted({device["manufacturer"] for device in DEVICES})
    manufacturers.append("Other / not listed")
    manufacturer = paged_select("Choose Chromebook manufacturer", manufacturers, str)
    if manufacturer is None:
        return None, None, None

    if manufacturer == "Other / not listed":
        custom_brand = ask_free_text("  Enter manufacturer (or blank to skip): ")
        custom_model = ask_free_text("  Enter exact model name (or blank to skip): ")
        return custom_brand or None, custom_model or None, None

    models = [d for d in DEVICES if d["manufacturer"] == manufacturer]
    models.append({
        "manufacturer": manufacturer,
        "model": "Other model / not listed",
        "board": "Not provided",
        "custom": True,
    })
    selected = paged_select(
        f"{manufacturer}: choose model",
        models,
        lambda item: item["model"],
    )
    if selected is None:
        return manufacturer, None, None
    if selected.get("custom"):
        custom_model = ask_free_text("  Enter exact model name (or blank to skip): ")
        return manufacturer, custom_model or None, None
    return manufacturer, selected["model"], selected


def browse_catalog() -> None:
    manufacturers = sorted({device["manufacturer"] for device in DEVICES})
    selected_brand = paged_select("Browse Chromebook catalog: choose brand", manufacturers, str)
    if selected_brand is None:
        return
    models = [d for d in DEVICES if d["manufacturer"] == selected_brand]
    while True:
        chosen = paged_select(
            f"{selected_brand}: model catalog",
            models,
            lambda item: item["model"],
        )
        if chosen is None:
            return
        header("Catalog entry")
        show_model_record(chosen)
        print(f"\n  Reference source: {URLS['MrChromebox supported devices']}")
        pause()


def ask_hardware() -> dict[str, Any]:
    ram = choose_value("How much RAM is installed?", [
        ("2 GB", 2), ("4 GB", 4), ("8 GB", 8), ("16 GB", 16),
        ("32 GB", 32), ("Other / exact amount unknown", "other"),
        ("I don't know / skip", None),
    ])
    if ram == "other":
        raw = ask_free_text("  RAM in GB (number only; blank to skip): ")
        try:
            ram = float(raw) if raw else None
        except ValueError:
            print("  Could not read that number; RAM will be marked unknown.")
            ram = None

    cpu = choose_value("Choose the closest processor label", [
        ("Intel Celeron", "Intel Celeron"),
        ("Intel Pentium", "Intel Pentium"),
        ("Intel Core i3", "Intel Core i3"),
        ("Intel Core i5", "Intel Core i5"),
        ("Intel Core i7", "Intel Core i7"),
        ("Other Intel / Intel Inside", "Other Intel"),
        ("AMD", "AMD"),
        ("MediaTek", "MediaTek"),
        ("Qualcomm / Snapdragon", "Qualcomm"),
        ("Rockchip", "Rockchip"),
        ("Other / not sure", None),
        ("I don't know / skip", None),
    ])
    architecture = choose_value("What CPU architecture does it use?", [
        ("Intel/AMD 64-bit (x86_64)", "x86_64"),
        ("ARM / ARM64", "arm"),
        ("Other / unsure", None),
        ("I don't know / skip", None),
    ])
    storage = choose_value("How much internal storage does it have?", [
        ("16 GB", 16), ("32 GB", 32), ("64 GB", 64), ("128 GB", 128),
        ("256 GB", 256), ("512 GB", 512), ("1 TB (1024 GB)", 1024),
        ("Other / exact amount unknown", "other"),
        ("I don't know / skip", None),
    ])
    if storage == "other":
        raw = ask_free_text("  Storage in GB (number only; blank to skip): ")
        try:
            storage = float(raw) if raw else None
        except ValueError:
            print("  Could not read that number; storage will be marked unknown.")
            storage = None

    board = ask_free_text(
        "\n  Board/HWID (optional; enter the first board word if you know it): "
    )
    return {
        "ram_gb": ram if isinstance(ram, (int, float)) else None,
        "cpu": cpu,
        "architecture": architecture,
        "storage_gb": storage if isinstance(storage, (int, float)) else None,
        "board": board or None,
    }


def recommend_os(hardware: dict[str, Any]) -> list[dict[str, Any]]:
    architecture = hardware["architecture"]
    ram = hardware["ram_gb"]
    if architecture != "x86_64":
        return []

    candidates = []
    for option in OS_OPTIONS:
        if "x86_64" not in option.get("architectures", []):
            continue
        min_ram = option.get("suggested_min_ram_gb", 0)
        if ram is None or ram >= min_ram:
            candidates.append(option)
    if ram is not None and ram <= 4:
        candidates.sort(key=lambda item: (item.get("lightweight_rank", 99), item["name"]))
    elif ram is not None and ram >= 8:
        candidates.sort(key=lambda item: (item.get("everyday_rank", 99), item["name"]))
    else:
        candidates.sort(key=lambda item: (item.get("balanced_rank", 99), item["name"]))
    return candidates


def run_wizard() -> None:
    brand, model_name, model_record = choose_device()
    if brand is None and model_name is None:
        return

    header("Hardware questions")
    hardware = ask_hardware()
    if hardware["architecture"] is None:
        header("Architecture not confirmed")
        print("\n  I cannot safely choose a generic installer image yet.")
        print("  Chromebook ARM models need device-specific OS images and instructions.")
        print("  Intel/AMD x86_64 models and ARM models are not interchangeable.")
        print("\n  Check the exact CPU/board using the official device documentation.")
        pause()
        return
    if hardware["architecture"] == "arm":
        header("ARM Chromebook")
        print("\n  Do not use the x86_64 ISO suggestions in this app on an ARM Chromebook.")
        print("  MrChromebox firmware supports Intel/AMD x86_64 devices, not ARM devices.")
        print("  That does NOT mean no ARM Linux option exists; it means support is")
        print("  specific to the exact Chromebook board and must be researched separately.")
        print(f"\n  Reference: {URLS['MrChromebox known issues']}")
        pause()
        return

    header("Your research summary")
    print(f"\n  Device:       {(brand or 'Unknown')} {(model_name or 'model unknown')}")
    print(f"  RAM:          {hardware['ram_gb'] if hardware['ram_gb'] is not None else 'Unknown'} GB")
    print(f"  Processor:    {hardware['cpu'] or 'Unknown'}")
    print(f"  Architecture: {hardware['architecture']}")
    print(f"  Storage:      {hardware['storage_gb'] if hardware['storage_gb'] is not None else 'Unknown'} GB")
    print(f"  Board/HWID:   {hardware['board'] or 'Not supplied'}")

    if model_record:
        print(f"\n  Catalog board reference: {model_record.get('board', 'Not listed')}")
        print("  Treat this only as a lead. Match the actual board/HWID on your device.")

    print("\n  General x86_64 Linux candidates to research:")
    candidates = recommend_os(hardware)
    if not candidates:
        print("    No candidate matched the available RAM information.")
    for item in candidates:
        print(f"\n    - {item['name']} ({item['desktop']})")
        wrap(item["why"])
        print(f"      Official download: {item['url']}")

    if hardware["storage_gb"] is not None and hardware["storage_gb"] <= 32:
        print("\n  Storage caution: 32 GB or less can be restrictive. Check the")
        print("  distribution's current disk-space guidance and leave room for updates.")
    print("\n  IMPORTANT: These are general Linux candidates, not a compatibility verdict.")
    print("  Verify Wi-Fi, audio, trackpad, touchscreen, sleep, graphics and boot support")
    print("  for the exact board on the Chrultrabook compatibility pages.")
    print("  Firmware availability does not guarantee all device features will work.")
    print("\n  Do not erase ChromeOS or change firmware until you have checked the")
    print("  exact board, backed up important data, and read the official instructions.")
    print(f"\n  Firmware list: {URLS['MrChromebox supported devices']}")
    print(f"  OS compatibility: {URLS['Chrultrabook compatibility']}")
    pause()


def show_os_library() -> None:
    header("Operating system library")
    for item in OS_OPTIONS:
        print(f"\n  {item['name']} — {item['desktop']}")
        wrap(item["why"])
        print(f"    Official download: {item['url']}")
        print(f"    Architecture: {', '.join(item.get('architectures', []))}")
    print("\n  These are project suggestions to research, not guarantees of Chromebook support.")
    pause()


def usb_guide() -> None:
    header("USB installer preparation")
    steps = [
        "Identify the exact Chromebook board/HWID and read its current compatibility documentation before planning an installation.",
        "Back up files you care about. An OS installation or firmware change can erase local data or make the Chromebook boot differently.",
        "Choose an OS image built for the Chromebook's CPU architecture. Never use an x86_64 image on an ARM device.",
        "Download the ISO only from the operating system's official website. Check the published checksum/signature when the project provides one.",
        "On a separate Windows PC, insert a USB drive with enough capacity for the image. The USB will be erased during image writing.",
        "Open Rufus from its official website. Select the correct USB device and the downloaded ISO under Boot selection.",
        "Do not guess the Partition scheme or Target system. Use the settings specified by the OS image's official documentation and the exact Chromebook firmware instructions.",
        "Check the Chromebook boot path before choosing Rufus settings. RW_LEGACY and UEFI Full ROM are different firmware paths; they are not interchangeable. UEFI Full ROM replaces stock firmware and removes ChromeOS boot/recovery, while RW_LEGACY retains the stock path on supported boards.",
        "If Rufus asks for ISO mode or DD mode, follow the distribution's official USB-writing instructions. There is no single mode that is right for every ISO.",
        "Start the write only after checking that the selected device is the USB drive, not another storage device. Wait for Rufus to finish, then safely eject it.",
        "Before booting/installing, confirm the Chromebook has a supported boot method for its exact board. Do not follow generic firmware-flashing or write-protect instructions.",
    ]
    for index, step in enumerate(steps, start=1):
        wrap(f"{index}. {step}", indent="  ")
    print("\n  Official tools and references:")
    print(f"    Rufus: {URLS['Rufus']}")
    print(f"    MrChromebox supported boards: {URLS['MrChromebox supported devices']}")
    print(f"    Chrultrabook device compatibility: {URLS['Chrultrabook compatibility']}")
    print("\n  This guide prepares a USB only. It does not tell you to flash firmware")
    print("  or install an OS until device-specific compatibility has been verified.")
    pause()


def verification_notes() -> None:
    header("How Chromebook support is checked")
    notes = [
        "The exact ChromeOS board/device name (from the HWID) is the key identifier for MrChromebox firmware support. A retail model name alone is not enough.",
        "The board name is the first part of the HWID. The official documentation explains where to find it in Recovery Mode or Developer Mode.",
        "MrChromebox firmware support is for Intel/AMD x86_64 Chromebooks. ARM devices are not supported by that firmware project.",
        "Firmware availability is separate from operating-system driver support. A Chromebook may boot Linux while features such as audio, Wi-Fi, touchscreen, trackpad, camera or suspend still need checking.",
        "Read the live supported-device list and the Chrultrabook compatibility information for the exact board and variant. Re-check before any hardware or firmware work.",
        "Do not rely on a catalog match, video, forum post, or a similar-looking model as proof of support.",
        "RW_LEGACY and UEFI Full ROM are different firmware choices. RW_LEGACY retains the stock ChromeOS firmware path and can allow dual-boot on supported boards; UEFI Full ROM replaces stock firmware and removes the ChromeOS boot/recovery path. The exact board determines which choices exist.",
        "BOOT_STUB is deprecated in the current MrChromebox documentation. Treat old guides mentioning it as outdated.",
        "This app explains the choices but does not provide firmware installation or write-protect procedures. Read the exact official documentation before making any changes.",
    ]
    for note in notes:
        wrap("• " + note, indent="  ")
    print("\n  Official pages:")
    print(f"    {URLS['MrChromebox supported devices']}")
    print(f"    {URLS['Chrultrabook compatibility']}")
    print(f"    {URLS['MrChromebox known issues']}")
    pause()


def links_menu() -> None:
    header("Official links")
    for number, (name, url) in enumerate(URLS.items(), start=1):
        print(f"\n  [{number}] {name}")
        print(f"      {url}")
    print("\n  Copy a URL above into your browser. This app does not open websites automatically.")
    pause()


def main() -> None:
    while True:
        header("Main menu")
        print("\n  [1] Guided Chromebook questionnaire + OS suggestions")
        print("  [2] Browse manufacturer and model catalog")
        print("  [3] Browse operating systems")
        print("  [4] USB installer preparation guide")
        print("  [5] How board/HWID compatibility works")
        print("  [6] Official documentation links")
        print("  [0] Exit")
        choice = input("\n  Enter a number, then press Enter: ").strip()
        if choice == "1":
            run_wizard()
        elif choice == "2":
            browse_catalog()
        elif choice == "3":
            show_os_library()
        elif choice == "4":
            usb_guide()
        elif choice == "5":
            verification_notes()
        elif choice == "6":
            links_menu()
        elif choice == "0":
            print("\n  Thanks for using ChromeOS Freedom.")
            break
        else:
            print("  Please choose one of the menu numbers.")
            pause()


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n\n  Exiting ChromeOS Freedom.")
