import unittest
from mppsolar.protocols.jkv11 import jkv11 as pi


class test_jkv11_decode(unittest.TestCase):
    maxDiff = None

    def test_getCellData_charging(self):
        """a charge current above 32.767 A, which does not fit in a signed 16 bit field"""
        protocol = pi()
        response = bytes.fromhex(
            "55aaeb900226f50cfa0cf90c010df90cff0cf90cf90c000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000ff000000fa0c0b00030038003900380038003800380037003800000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000e50000000000d36700004b371000fc9c0000bd00b700000000006df8020d58890000c04504000e0000008ece3f0064000000c101360001010000000000000000000000000000ff0001000000fc03c5000000cafa4040d3000000610a941b00010001bd05000046f98a0000000000e50000000000000000000000000000000000000000000000000000000000000000feff7fdc0f010000000000009a"
        )
        command = "getCellData"
        protocol.get_full_command(command)
        result = protocol.decode(response, command)
        self.assertEqual(result["Battery_Voltage"], [26.579, "V"])
        self.assertEqual(result["Battery_Current"], [40.188, "A"])
        self.assertEqual(result["Battery_Power"], [1062.731, "W"])
        self.assertEqual(result["Balance_Current"], [-1.939, "A"])
        self.assertEqual(result["MOS_Temp"], [22.9, "°C"])
        self.assertEqual(result["Battery_T1"], [18.9, "°C"])
        self.assertEqual(result["Percent_Remain"], [13, "%"])
