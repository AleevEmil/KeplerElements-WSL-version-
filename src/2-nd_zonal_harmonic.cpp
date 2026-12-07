#include <2-nd_zonal_harmonic.hpp>
#include <RVToKep.hpp>
#include <cmath>

const double J2 = 1.08263e-3;
const double RE = 6378137.0;

Vector_3D computeJ2Acceleration(const Vector_3D& r, double mu) {
    double x = r(0), y = r(1), z = r(2);
    double r2 = r.squaredNorm();              // r^2 = x^2 + y^2 + z^2
    double r_norm = std::sqrt(r2);      // |r|
    double r3 = r2 * r_norm;        // r^3
    
    double z2_r2 = (z * z) / r2;
    double factor = 1.5 * J2 * (RE * RE) / r2;

    double ax = -(mu * x / r3) * (1.0 + factor * (1.0 - 5.0 * z2_r2));
    double ay = -(mu * y / r3) * (1.0 + factor * (1.0 - 5.0 * z2_r2));
    double az = -(mu * z / r3) * (1.0 + factor * (3.0 - 5.0 * z2_r2));

    return Vector_3D(ax, ay, az);
}

TrajectoryData integrateJ2(const Vector_3D& r0, const Vector_3D& v0, double dt, int num_steps, double mu) {
    TrajectoryData data;
    data.time.reserve(num_steps + 1);
    data.positions.reserve(num_steps + 1);
    data.velocities.reserve(num_steps + 1);
    data.elements.reserve(num_steps + 1);

    Vector_3D r = r0;
    Vector_3D v = v0;
    double t = 0.0;

    // Сохраняем начальное состояние
    data.time.push_back(t);
    data.positions.push_back(r);
    data.velocities.push_back(v);
    data.elements.push_back(RVToKepler(r, v, mu));

    // RK4 интегратор
    for (int i = 0; i < num_steps; ++i) {
        // k1
        Vector_3D k1_r = v;
        Vector_3D k1_v = computeJ2Acceleration(r, mu);

        // k2
        Vector_3D r2 = r + 0.5 * dt * k1_r;
        Vector_3D v2 = v + 0.5 * dt * k1_v;
        Vector_3D k2_r = v2;
        Vector_3D k2_v = computeJ2Acceleration(r2, mu);

        // k3
        Vector_3D r3 = r + 0.5 * dt * k2_r;
        Vector_3D v3 = v + 0.5 * dt * k2_v;
        Vector_3D k3_r = v3;
        Vector_3D k3_v = computeJ2Acceleration(r3, mu);

        // k4
        Vector_3D r4 = r + dt * k3_r;
        Vector_3D v4 = v + dt * k3_v;
        Vector_3D k4_r = v4;
        Vector_3D k4_v = computeJ2Acceleration(r4, mu);

        // Обновление состояния
        r += (dt / 6.0) * (k1_r + 2.0 * k2_r + 2.0 * k3_r + k4_r);
        v += (dt / 6.0) * (k1_v + 2.0 * k2_v + 2.0 * k3_v + k4_v);
        
        t += dt;

        // Сохраняем шаг
        data.time.push_back(t);
        data.positions.push_back(r);
        data.velocities.push_back(v);
        data.elements.push_back(RVToKepler(r, v, mu));
    }

    return data;
}