#include "vehicle.h"

#include <algorithm>
#include <cmath>

namespace {
constexpr double kMaxSpeed = 240.0;
constexpr double kIdleRpm = 850.0;
constexpr double kMaxRpm = 6500.0;
}

void vehicle_create(VehicleState* state) {
    if (state == nullptr) {
        return;
    }
    state->speed_kph = 0.0;
    state->engine_rpm = kIdleRpm;
    state->coolant_c = 20.0;
    state->battery_v = 12.6;
}

void vehicle_update(VehicleState* state, double throttle, double brake, double dt) {
    if (state == nullptr || !std::isfinite(dt) || dt <= 0.0) {
        return;
    }

    const double safeThrottle = std::clamp(throttle, 0.0, 1.0);
    const double safeBrake = std::clamp(brake, 0.0, 1.0);
    const double acceleration = 8.0 * safeThrottle - 11.0 * safeBrake;
    state->speed_kph = std::clamp(
        state->speed_kph + acceleration * dt, 0.0, kMaxSpeed);

    const double rpmDemand = kIdleRpm + state->speed_kph * 24.0 + safeThrottle * 1800.0;
    state->engine_rpm = std::clamp(rpmDemand, kIdleRpm, kMaxRpm);

    state->coolant_c += (state->speed_kph > 0.0 ? 0.02 : -0.01) * dt
                        + safeThrottle * 0.01 * dt;
    state->coolant_c = std::clamp(state->coolant_c, 20.0, 125.0);
    state->battery_v = 12.6 + state->engine_rpm / kMaxRpm * 1.1;
    if (state->speed_kph < 0.1) {
        state->battery_v = 12.4;
    }
}

HealthStatus vehicle_health(const VehicleState* state) {
    HealthStatus status{};
    if (state == nullptr) {
        return status;
    }
    status.is_running = state->engine_rpm > kIdleRpm ? 1 : 0;
    status.coolant_warning = state->coolant_c > 105.0 ? 1 : 0;
    status.battery_warning = state->battery_v < 11.8 ? 1 : 0;
    status.overspeed_warning = state->speed_kph > 220.0 ? 1 : 0;
    return status;
}
