# Hardware know to work

- Raspberry Pi 4
  - USB cable to USB port of inverter
  - connected to 1x TT-NEW1K  (/dev/hidraw0 on Pi)

- Raspberry Pi 3
  - 2x USB to serial adapters (like https://www.adafruit.com/product/18)
  - connected to 2x PIP-4048MS inverters connected in parallel

- Raspberry Pi 3
  - USB cable to USB port of inverter
  - connected to 1x PIP-4048MS (/dev/hidraw0 on Pi)

- Raspberry Pi
  - 3x USB to serial adapters
  - connected to 3x LV5048 inverters

- Ubuntu 2020.04
  - Direct USB connection to Inverter (LV5048)
  - see [documented approach](ubuntu_install.md)

- U5648MS on Kubuntu 22.04 (direct USB)
  - A user confirmed that `mpp-solar -p /dev/hidraw1 -c QPI` returned PI30. Substitute the device path on your system.
  - With PI30, `--getstatus` combines QPIGS and Q1. To inspect Q1 on its own, run `mpp-solar -p /dev/hidraw1 -P PI30 -c Q1`.
  - This model returned ten extra Q1 values (positions 18–27). The decoder shows these as unknown because their meanings are undocumented. [User report and maintainer explanation](https://github.com/jblance/mpp-solar/issues/525)

- Any x86 PC
  - with USB/RS232 port
  - with Bluetooth 4.0+
