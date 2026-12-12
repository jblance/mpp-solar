import unittest
from mppsolar.protocols.jk02_32 import jk02_32 as pi


class test_jk02_32_decode(unittest.TestCase):
    maxDiff = None

    def test_getCellData_jk_b2a8s20p(self):
        """test the decode of a JK-B2A8S20P getCellData response"""
        protocol = pi()
        response = bytes.fromhex(
            "55aaeb90027b8c0d8e0d880d880d880d880d860d860d000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000ff000000890d09000105340031002c002e002f00370043003d00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000ee0000000000456c00000000000000000000cc00cb000000000000000064d7990100289a010001000000231f020064000000f8232c0101010000000000000000000000000000ff000100000016030000000088d93f4000000000d30a000000010001bc0600001fdfb50600000000ee00000000007503aaef050c970000008051010000000000000000000000000000feff7fdc0f0100800300000066"
        )
        command = "getCellData"
        protocol.get_full_command(command)
        result = protocol.decode(response, command)

        self.assertEqual(result["Header"], ["55aaeb90", ""])
        self.assertEqual(result["Record_Type"], ["02", ""])
        self.assertEqual(result["Record_Counter"], [123, ""])
        self.assertEqual(result["Voltage_Cell01"], [3.468, "V"])
        self.assertEqual(result["Voltage_Cell02"], [3.47, "V"])
        self.assertEqual(result["Voltage_Cell03"], [3.464, "V"])
        self.assertEqual(result["Voltage_Cell04"], [3.464, "V"])
        self.assertEqual(result["Voltage_Cell05"], [3.464, "V"])
        self.assertEqual(result["Voltage_Cell06"], [3.464, "V"])
        self.assertEqual(result["Voltage_Cell07"], [3.462, "V"])
        self.assertEqual(result["Voltage_Cell08"], [3.462, "V"])
        self.assertEqual(result["Voltage_Cell09"], [0.0, "V"])
        self.assertEqual(result["Average_Cell_Voltage"], [3.465, "V"])
        self.assertEqual(result["Delta_Cell_Voltage"], [0.009, "V"])
        self.assertEqual(result["Resistance_Cell01"], [0.052, "Ohm"])
        self.assertEqual(result["Resistance_Cell08"], [0.061, "Ohm"])
        self.assertEqual(result["MOS_Temp"], [23.8, "°C"])
        self.assertEqual(result["Battery_Voltage"], [27.717, "V"])
        self.assertEqual(result["Battery_Power"], [0.0, "W"])
        self.assertEqual(result["Battery_Current"], [0.0, "A"])
        self.assertEqual(result["Battery_T1"], [20.4, "°C"])
        self.assertEqual(result["Battery_T2"], [20.3, "°C"])
        self.assertEqual(result["Balance_Current"], [0.0, "A"])
        self.assertEqual(result["Percent_Remain"], [100, "%"])
        self.assertEqual(result["Capacity_Remain"], [104.919, "Ah"])
        self.assertEqual(result["Nominal_Capacity"], [105.0, "Ah"])
        self.assertEqual(result["Cycle_Count"], [1, ""])
        self.assertEqual(result["Cycle_Capacity"], [139.043, "Ah"])
        self.assertEqual(result["Time"], ["227D15H53M28S", ""])
