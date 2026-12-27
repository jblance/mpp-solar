from importlib.util import find_spec
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from mppsolar import inout
from mppsolar.devices.jkbms import jkbms


class TestJkBleTransport(unittest.TestCase):
    address = "00:11:22:33:44:55"

    def setUp(self):
        if find_spec("bluepy") is None:
            # Only the delegate base class is needed to import the transport.
            bluepy = SimpleNamespace(btle=SimpleNamespace(DefaultDelegate=object))
            self.enterContext(patch.dict(vars(inout)))
            self.enterContext(patch.dict("sys.modules", bluepy=bluepy))

    def test_jkpb_default_over_bluetooth(self):
        device = jkbms(port=self.address, protocol="JKPB")
        port = device._port
        with (
            patch.object(port, "send_and_receive", wraps=port.send_and_receive) as send,
            patch.object(port, "ble_connect") as connect,
            patch("time.sleep") as sleep,
        ):
            result = device.run_command("")
        self.assertEqual(result, {"ERROR": ["JKPB command getBalancerData is not implemented in this Bluetooth transport", ""]})
        send.assert_called_once()
        connect.assert_not_called()
        sleep.assert_not_called()

    def test_supported_bluetooth_commands(self):
        for command, record, field, expected in (
            ("getCellData", "2", "Voltage_Cell01", [3.374, "V"]),
            ("getInfo", "3", "Device Model", ["JK-B2A24S", ""]),
        ):
            with self.subTest(command=command):
                device = jkbms(port=self.address, protocol="JK02")
                protocol = device._protocol
                frame = protocol.get_full_command(command)
                sample = protocol.get_command_defn(command)["test_responses"][0]
                with (
                    patch.object(device._port, "ble_connect", return_value=True) as connect,
                    patch.object(device._port, "ble_get_data", return_value=sample) as read,
                    patch.object(device._port, "ble_disconnect") as disconnect,
                ):
                    result = device.run_command(command)
                connect.assert_called_once_with(self.address, protocol, record)
                read.assert_called_once_with(frame)
                disconnect.assert_called_once_with()
                self.assertEqual(result[field], expected)
