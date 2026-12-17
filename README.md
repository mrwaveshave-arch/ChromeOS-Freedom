# ChromeOS Freedom

A menu-driven Windows terminal tool for researching alternate operating systems on Chromebooks.

## Run it

1. Install Python 3.10 or newer from https://www.python.org/downloads/.
2. Download this repository (Code → Download ZIP) and extract it.
3. Double-click \`run.bat\`, or open Command Prompt in the project folder and run:
   \`\`\`bat
   py chromeos_freedom.py
   \`\`\`

No third-party Python packages are required.

## Menu

- Guided Chromebook questionnaire: manufacturer/model, RAM, CPU label, CPU architecture, storage, and optional board/HWID.
- Manufacturer/model browser with a paginated, searchable list.
- General Linux candidates with official download links.
- USB installer preparation checklist for Rufus.
- Board/HWID compatibility notes and official reference links.

## Important limitations

- This is a research helper. It does **not** flash firmware, edit partitions, erase drives, or install an operating system.
- The model catalog is a curated subset of examples from the MrChromebox supported-device table, not a complete Chromebook database.
- A retail model name is not enough to establish firmware support. Verify the exact board/HWID on the Chromebook and compare it with the current official list.
- MrChromebox firmware support is for Intel/AMD x86_64 Chromebooks, not ARM devices. ARM Chromebooks need board-specific research.
- Firmware availability does not guarantee that Linux drivers for Wi-Fi, audio, trackpad, touchscreen, camera, graphics, or sleep will work.
- OS suggestions are general x86_64 candidates based on the RAM answer. They are not device-specific compatibility guarantees.
- Rufus settings are not universal. Partition scheme, target system, and ISO/DD writing mode must follow the selected distribution's official instructions and the exact device's boot documentation.

## Official references

- MrChromebox supported devices: https://docs.mrchromebox.tech/docs/supported-devices.html
- MrChromebox known issues: https://docs.mrchromebox.tech/docs/known-issues.html
- Chrultrabook device compatibility: https://chrultrabook.github.io/docs/
- Rufus: https://rufus.ie/
- Debian: https://www.debian.org/distrib/
- Lubuntu: https://lubuntu.me/downloads/
- Linux Mint: https://linuxmint.com/download.php
- Fedora LXQt Spin: https://fedoraproject.org/spins/lxqt/download/

## Project status

Early beta. The catalog and recommendations need testing and continued maintenance. Always re-check official documentation before making changes to a Chromebook.
