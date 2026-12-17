# USB installer preparation (general checklist)

This guide covers writing an operating-system image to USB from a separate Windows PC. It does not cover flashing Chromebook firmware or installing to a Chromebook.

1. Identify the Chromebook's exact board/HWID and read the current device-specific compatibility documentation first.
2. Back up important files. Installing an operating system or changing firmware can erase local data or alter how the device boots.
3. Choose an image for the correct CPU architecture. Do not use an x86_64 image on an ARM Chromebook.
4. Download the ISO from the operating system project's official website. Verify the published checksum or signature when available.
5. Insert a USB drive with enough free capacity for the image. Writing the image erases the selected USB drive.
6. Open Rufus from https://rufus.ie/. Select the USB drive and the downloaded ISO.
7. Do not guess the Partition scheme or Target system. Follow the OS image documentation and the exact Chromebook's supported boot documentation.
8. If Rufus asks for ISO mode or DD mode, follow the distribution's official USB-writing instructions. There is no universal correct choice.
9. Check the selected device carefully before starting. When writing finishes, safely eject the USB drive.
10. Before using the USB to boot or install, verify that the exact Chromebook board has a supported boot path and review the matching official instructions.

Useful references:
- Rufus: https://rufus.ie/
- MrChromebox supported devices: https://docs.mrchromebox.tech/docs/supported-devices.html
- Chrultrabook compatibility: https://chrultrabook.github.io/docs/

This is not a device-specific firmware guide. Never infer firmware support from the Chromebook's brand or retail model name alone.
