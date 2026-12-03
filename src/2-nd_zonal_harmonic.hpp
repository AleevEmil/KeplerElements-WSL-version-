#pragma once
#include <vector>
#include <KeplerElements.hpp>

// Для Python
struct TrajectoryData {
    std::vector<double> time;
    std::vector<Vector_3D> positions;
    std::vector<Vector_3D> velocities;
    std::vector<KeplerElements> elements;
};

TrajectoryData integrateJ2(const Vector_3D& r0, const Vector_3D& v0, double dt, int num_steps, double mu);

Vector_3D computeJ2Acceleration(const Vector_3D& r, double mu);