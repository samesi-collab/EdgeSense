#include <iostream>
using namespace std;

int main() {

    double temperature;
    double vibration;

    cout << "=================================\n";
    cout << "       EDGESENSE SYSTEM\n";
    cout << "  Machine Condition Monitoring\n";
    cout << "=================================\n";

    cout << "Enter machine temperature (C): ";
    cin >> temperature;

    cout << "Enter machine vibration (mm/s): ";
    cin >> vibration;

    // Machine condition classification
    if (vibration > 4.1191182136535645) {

        cout << "\nMachine Status: ABNORMAL\n";

    }
    else if (temperature > 62.329030990600586) {

        cout << "\nMachine Status: ABNORMAL\n";

    }
    else {

        cout << "\nMachine Status: NORMAL\n";

    }

    return 0;
}