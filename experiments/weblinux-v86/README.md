# WebLinux and v86 for a miniature workstation

The workstation needs a computer of its own. The emulator reads a firmware image, boots a Linux kernel and accepts commands at its serial console. The independent trial printed **Linux 5.6.15**. [Console transcript](boot-transcript.txt) · [Source review](review.md) · [Research record](../../records/weblinux-v86.v2.json).

Run `make test RUNTIME=/absolute/path/to/miniature-workstation/runtime` from this folder. It checks the pinned asset hashes before loading the emulator. Node runs the same CPU bundle used by the browser. The test stops its guest after reading its kernel version. It does not start an installed service, use a fleet machine or send the guest’s files off the machine.
