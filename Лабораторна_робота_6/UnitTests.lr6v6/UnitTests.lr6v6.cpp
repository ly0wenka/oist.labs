#include "pch.h"
#include "CppUnitTest.h"
#include "..\lr6v6\lr6v6.cpp"

using namespace Microsoft::VisualStudio::CppUnitTestFramework;

namespace SELabTests {
    TEST_CLASS(ComputeYTests) {
public:
    TEST_METHOD(NegativeX_DoubleSum) {
        // x = -1, n = 2:
        // i=1,j=1 -> 1/(-1-1-1) = -1/3
        // i=1,j=2 -> 1/(-1-1-2) = -1/4
        // i=2,j=1 -> 1/(-1-2-1) = -1/4
        // i=2,j=2 -> 1/(-1-2-2) = -1/5
        // expected = -1/3 - 1/4 - 1/4 - 1/5 = -62/60 = -1.0333333333...
        double actual = compute_y(-1.0, 2);
        Assert::AreEqual(-1.0333333333333333, actual, 1e-9);
    }

    TEST_METHOD(NonNegativeX_Product) {
        // x = 5, n = 5 -> i = 0..2 -> (5-0)*(5-1)*(5-2) = 5*4*3 = 60
        double actual = compute_y(5.0, 5);
        Assert::AreEqual(60.0, actual, 1e-9);
    }

    TEST_METHOD(ZeroX_Boundary_Product) {
        // x = 0, n = 4 -> i = 0..1 -> (0-0)*(0-1) = 0
        double actual = compute_y(0.0, 4);
        Assert::AreEqual(0.0, actual, 1e-9);
    }

    TEST_METHOD(InvalidN_Throws) {
        Assert::ExpectException<std::invalid_argument>([] {
            compute_y(-2.0, 0);
            });

        Assert::ExpectException<std::invalid_argument>([] {
            compute_y(2.0, 2);
            });
    }
    };
}