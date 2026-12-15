
#include <iostream>
#include <iomanip>
using namespace std;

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

    if (x < 0) {
        // Double summation
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= n; j++) {
                y += 1.0 / (x - i - j);
            }
        }
    }
    else {
        // Product
        y = 1;

        for (int i = 0; i <= n - 3; i++) {
            y *= (x - i);
        }
    }

    cout << fixed << setprecision(6);
    cout << "y = " << y << endl;

    return 0;
}
