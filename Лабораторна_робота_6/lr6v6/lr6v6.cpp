
#include <iostream>
#include <iomanip>

using namespace std;

double compute_y(double x, int n) {
    if (n < 1) {
        throw std::invalid_argument("n must be at least 1");
    }

    double y = 0.0;

    if (x < 0.0) {
        for (int i = 1; i <= n; ++i) {
            for (int j = 1; j <= n; ++j) {
                double denom = x - i - j;
                if (denom == 0.0) {
                    throw std::domain_error("Division by zero");
                }
                y += 1.0 / denom;
            }
        }
    }
    else {
        if (n < 3) {
            throw std::invalid_argument("n must be at least 3 when x >= 0");
        }
        y = 1.0;
        for (int i = 0; i <= n - 3; ++i) {
            y *= (x - i);
        }
    }

    return y;
}

int main() {
    double x, y = 0;
    int n;

    cout << "Enter x: ";
    cin >> x;

    cout << "Enter n: ";
    cin >> n;

    if (n < 1) {
        cout << "Error: n must be positive!" << endl;
        return 1;
    }    

    cout << fixed << setprecision(6);
    cout << "y = " << compute_y(x, n) << endl;

    return 0;
}
