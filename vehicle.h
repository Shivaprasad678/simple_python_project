#pragma once

extern "C" {

struct VehicleState {
    double speed_kph;
    double engine_rpm;
    double coolant_c;
    double battery_v;
};

struct HealthStatus {
    int is_running;
    int coolant_warning;
    int battery_warning;
    int overspeed_warning;
};

void vehicle_create(VehicleState* state);
void vehicle_update(VehicleState* state, double throttle, double brake, double dt);
HealthStatus vehicle_health(const VehicleState* state);

}
