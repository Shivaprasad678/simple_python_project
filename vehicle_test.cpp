#include "vehicle.h"

#include <cassert>
#include <cmath>
#include <iostream>

int main() {
    VehicleState state{};
    vehicle_create(&state);
    assert(std::abs(state.speed_kph) < 0.001);
    assert(std::abs(state.engine_rpm - 850.0) < 0.001);

    vehicle_update(&state, 1.0, 0.0, 10.0);
    assert(state.speed_kph > 79.0);
    assert(state.engine_rpm >= 850.0);

    vehicle_update(&state, 0.0, 1.0, 10.0);
    assert(state.speed_kph < 80.0);

    HealthStatus health = vehicle_health(&state);
    assert(health.coolant_warning == 0);
    assert(health.battery_warning == 0);
    std::cout << "C++ vehicle tests passed\n";
    return 0;
}
