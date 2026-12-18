# ChromeOS Freedom

A numbered Windows terminal app for researching alternative operating systems on Chromebooks.

## Run it

1. Install Python 3.10 or newer: https://www.python.org/downloads/
2. Download this repository using **Code → Download ZIP**, then extract it.
3. Double-click \`run.bat\`, or open Command Prompt in the project folder and run:
   \`\`\`bat
   py chromeos_freedom.py
   \`\`\`

No third-party Python packages are required.

## What it includes

- A guided Chromebook questionnaire for manufacturer/model, RAM, processor family, CPU architecture, storage, and optional board/HWID.
- A paginated, searchable Chromebook model catalog.
- A 40-entry OS catalog across six categories: Windows, ChromeOS/ChromiumOS, Linux, Android-based, BSD, and other systems.
- Architecture-aware research results for x86_64, 32-bit x86, ARM64/AArch64, and ARMv7.
- Official project links, suggested hardware requirements where useful, and Chromebook-specific caveats.
- A USB image preparation checklist explaining why Rufus settings must be checked for each OS image and boot path.

## Important: architecture is not compatibility

An OS having an x86_64 or ARM64 build does **not** mean it will boot on a Chromebook. For a real device, three separate questions must be answered:

1. Does the OS publish an image or port for this CPU architecture?
2. Can this exact Chromebook board boot it?
3. Are drivers available for Wi-Fi, audio, graphics, keyboard, touchpad, touchscreen, camera, sleep, and other hardware?

The wizard filters by CPU architecture and displays compatibility caveats. It does not claim to prove device support. The OS library also includes legacy, experimental, recovery-only, and non-recommended entries for reference; those are intentionally excluded from the wizard's candidate list.

## Chromebook firmware and hardware notes

- MrChromebox firmware is for Intel/AMD x86_64 Chromebooks; ARM Chromebooks are not supported by that firmware project.
- Firmware availability and operating-system driver support are separate.
- ARM64 Linux images still need a suitable boot chain, kernel, device tree, and drivers for the exact Chromebook board.
- Windows 11 x64 has Microsoft requirements including a supported CPU, TPM 2.0, Secure Boot capability, at least 4 GB RAM, and 64 GB storage. Even if a Chromebook appears to meet some requirements, its board/firmware/drivers may not.
- Windows 11 ARM64 requires Arm64 device drivers. An ARM Chromebook is not automatically a supported Windows-on-Arm PC.
- ChromeOS Flex is intended for certified Intel/AMD PC models, does not support ARM, and is not a general Chromebook recovery image.
- Windows 10 standard support ended October 14, 2025. Eligible enrolled consumer devices may receive Extended Security Updates through October 12, 2027; this does not make Windows 10 a current default recommendation.

## Official references

- MrChromebox supported devices: https://docs.mrchromebox.tech/docs/supported-devices.html
- MrChromebox known issues: https://docs.mrchromebox.tech/docs/known-issues.html
- Chrultrabook compatibility and installation notes: https://docs.chrultrabook.com/
- Microsoft Windows 11 requirements: https://support.microsoft.com/en-us/windows/experience/compatibility/windows-11-system-requirements
- Windows 11 downloads: https://www.microsoft.com/en-us/software-download/windows11
- ChromeOS Flex support: https://support.google.com/chromeosflex/
- Rufus: https://rufus.ie/

## Project limitations

- This is a research helper. It does **not** flash firmware, edit partitions, erase drives, or install an operating system.
- The Chromebook model catalog is a curated subset of examples, not a complete database. It primarily lists x86_64 boards from the MrChromebox supported-device table.
- A retail model name is not enough to establish firmware support. Verify the exact board/HWID on the Chromebook and compare it with current official documentation.
- OS versions, architecture support, download links, and device compatibility can change. Re-check the official project page before downloading or installing.
- Back up important files before any OS or firmware change. A full installation can erase local data.

Early beta. The catalog is broad but not literally every operating system ever made, and its contents need ongoing testing and maintenance.
