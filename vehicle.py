import ctypes
from pathlib import Path


class VehicleState(ctypes.Structure):
    _fields_ = [
        ("speed_kph", ctypes.c_double),
        ("engine_rpm", ctypes.c_double),
        ("coolant_c", ctypes.c_double),
        ("battery_v", ctypes.c_double),
    ]


class HealthStatus(ctypes.Structure):
    _fields_ = [
        ("is_running", ctypes.c_int),
        ("coolant_warning", ctypes.c_int),
        ("battery_warning", ctypes.c_int),
        ("overspeed_warning", ctypes.c_int),
    ]


class Vehicle:
    def __init__(self, library_path=None):
        if library_path is None:
            library_path = Path(__file__).resolve().parents[1] / "build" / "libvehicle.so"
        self._lib = ctypes.CDLL(str(library_path))
        self._lib.vehicle_create.argtypes = [ctypes.POINTER(VehicleState)]
        self._lib.vehicle_create.restype = None
        self._lib.vehicle_update.argtypes = [
            ctypes.POINTER(VehicleState),
            ctypes.c_double,
            ctypes.c_double,
            ctypes.c_double,
        ]
        self._lib.vehicle_update.restype = None
        self._lib.vehicle_health.argtypes = [ctypes.POINTER(VehicleState)]
        self._lib.vehicle_health.restype = HealthStatus

        self.state = VehicleState()
        self._lib.vehicle_create(ctypes.byref(self.state))

    def update(self, throttle, brake, dt):
        if not 0 <= throttle <= 1:
            raise ValueError("throttle must be between 0 and 1")
        if not 0 <= brake <= 1:
            raise ValueError("brake must be between 0 and 1")
        if dt <= 0:
            raise ValueError("dt must be positive")
        self._lib.vehicle_update(
            ctypes.byref(self.state), float(throttle), float(brake), float(dt)
        )

    def health(self):
        return self._lib.vehicle_health(ctypes.byref(self.state))

    def snapshot(self):
        return {
            "speed_kph": round(self.state.speed_kph, 2),
            "engine_rpm": round(self.state.engine_rpm, 1),
            "coolant_c": round(self.state.coolant_c, 2),
            "battery_v": round(self.state.battery_v, 2),
        }
