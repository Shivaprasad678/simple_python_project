import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "python"))

from vehicle import Vehicle


class VehicleTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.vehicle = Vehicle()

    def test_initial_state(self):
        snapshot = self.vehicle.snapshot()
        self.assertEqual(snapshot["speed_kph"], 0.0)
        self.assertGreater(snapshot["engine_rpm"], 0)

    def test_acceleration_and_braking(self):
        vehicle = Vehicle()
        vehicle.update(1.0, 0.0, 5.0)
        accelerated = vehicle.snapshot()["speed_kph"]
        vehicle.update(0.0, 1.0, 5.0)
        slowed = vehicle.snapshot()["speed_kph"]
        self.assertGreater(accelerated, 30.0)
        self.assertLess(slowed, accelerated)

    def test_rejects_invalid_controls(self):
        vehicle = Vehicle()
        with self.assertRaises(ValueError):
            vehicle.update(1.1, 0.0, 1.0)
        with self.assertRaises(ValueError):
            vehicle.update(0.0, -0.1, 1.0)
        with self.assertRaises(ValueError):
            vehicle.update(0.5, 0.0, 0.0)


if __name__ == "__main__":
    unittest.main()
