#include <gtest/gtest.h>
#include <OrbitPredict.hpp>
#include <RVToKep.hpp>
#include <KepToRV.hpp>
#include <cmath>
#include <numbers>

const double mu_SI = 3.986004418e14;

// Тест для разных орбит 
TEST(KeplerTests, RoundTripMultipleOrbits) {
    // Тестируем эксцентриситеты от 0 (круговая) до 0.9 (сильно вытянутая)
    for (double e = 0.0; e <= 0.9; e += 0.1) {
        KeplerElements kep;
        kep.a = 7.0e6;      // 7000 км в метрах
        kep.e = e;
        kep.i = 0.5;        // наклонение
        kep.RAAN = 0.3;
        kep.w = 0.4;
        kep.nu = 0.5;

        auto [r1, v1] = KeplerToRV(kep, mu_SI);
        KeplerElements kep_out = RVToKepler(r1, v1, mu_SI);
        
        auto [r2, v2] = KeplerToRV(kep_out, mu_SI);
        
        // Проверка на попадание в ту же точку
        EXPECT_NEAR((r1 - r2).norm(), 0.0, 1e-3) << "Failed for e = " << e; // 1e-3 метра = 1 мм
        EXPECT_NEAR((v1 - v2).norm(), 0.0, 1e-6) << "Failed for e = " << e; // 1e-6 м/с = 1 микрон/с
    }
}

// Тест на сохранение энергии 
TEST(ConservationTests, EnergyConservation) {
    Vector_3D r0(7.0e6, 0.0, 0.0); // 7000 км
    Vector_3D v0(0.0, std::sqrt(mu_SI / 7.0e6), 2000.0); // 2 км/с по нормали
    
    double E0 = 0.5 * v0.squaredNorm() - mu_SI / r0.norm();
    
    double dt = 3600.0; // 1 час в секундах
    for (int i = 1; i <= 10; ++i) {
        auto [r, v] = predictOrbit(r0, v0, dt * i, mu_SI);
        double E = 0.5 * v.squaredNorm() - mu_SI / r.norm();
        EXPECT_NEAR(E, E0, 1e-2); // Допуск 0.01 Дж/кг (энергия измеряется в больших числах)
    }
}

// Тест на сохранение момента импульса 
TEST(ConservationTests, AngularMomentumConservation) {
    Vector_3D r0(7.0e6, 0.0, 0.0);
    Vector_3D v0(0.0, std::sqrt(mu_SI / 7.0e6), 2000.0);
    
    Vector_3D h0 = r0.cross(v0);
    
    double dt = 3600.0;
    for (int i = 1; i <= 10; ++i) {
        auto [r, v] = predictOrbit(r0, v0, dt * i, mu_SI);
        Vector_3D h = r.cross(v);
        
        EXPECT_NEAR(h(0), h0(0), 1.0);  
        EXPECT_NEAR(h(1), h0(1), 1.0);
        EXPECT_NEAR(h(2), h0(2), 1.0);
    }
}