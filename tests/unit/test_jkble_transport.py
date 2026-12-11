from importlib.util import find_spec
import unittest
from unittest.mock import patch

from mppsolar.devices.jkbms import jkbms


@unittest.skipUnless(find_spec("bluepy"), "requires the optional Bluetooth dependency")
class TestJkBleTransport(unittest.TestCase):
    address = "00:11:22:33:44:55"

    def test_jkpb_default_over_bluetooth(self):
        device = jkbms(port=self.address, protocol="JKPB")
        with patch.object(device._port, "ble_connect") as connect, patch("time.sleep") as sleep:
            result = device.run_command("")
        self.assertIn("getBalancerData", result["ERROR"][0])
        self.assertIn("JKPB", result["ERROR"][0])
        self.assertIn("Bluetooth", result["ERROR"][0])
        connect.assert_not_called()
        sleep.assert_not_called()

    def test_supported_bluetooth_command(self):
        device = jkbms(port=self.address, protocol="JK02")
        protocol = device._protocol
        command = "getCellData"
        frame = protocol.get_full_command(command)
        sample = protocol.get_command_defn(command)["test_responses"][0]
        with patch.object(device._port, "ble_connect", return_value=True) as connect, \
                patch.object(device._port, "ble_get_data", return_value=sample) as read, \
                patch.object(device._port, "ble_disconnect") as disconnect:
            result = device._port.send_and_receive(command=command, protocol=protocol)
        connect.assert_called_once_with(self.address, protocol, "2")
        read.assert_called_once_with(frame)
        disconnect.assert_called_once_with()
        self.assertEqual(result, sample)
