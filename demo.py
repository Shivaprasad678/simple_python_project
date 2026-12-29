from vehicle import Vehicle


def main():
    vehicle = Vehicle()
    print("Automotive telemetry demo")
    for i in range(12):
        throttle = 0.8 if i < 7 else 0.2
        brake = 0.0 if i < 9 else 0.7
        vehicle.update(throttle, brake, 1.0)
        snapshot = vehicle.snapshot()
        health = vehicle.health()
        warnings = [
            name
            for name, active in (
                ("coolant", health.coolant_warning),
                ("battery", health.battery_warning),
                ("overspeed", health.overspeed_warning),
            )
            if active
        ]
        print(
            f"{i + 1:02d}: "
            f"{snapshot['speed_kph']:6.2f} km/h  "
            f"{snapshot['engine_rpm']:7.1f} rpm  "
            f"{snapshot['coolant_c']:5.2f} C  "
            f"{snapshot['battery_v']:4.2f} V"
            + (f"  WARNING: {', '.join(warnings)}" if warnings else "")
        )


if __name__ == "__main__":
    main()
