#include <iostream>
#include <iomanip>
using namespace std;

const double VIBRATION_LIMIT = 4.1191182136535645;
const double TEMPERATURE_LIMIT = 62.329030990600586;

string classifyMachine(double temperature, double vibration) {

    if (vibration > VIBRATION_LIMIT ||
        temperature > TEMPERATURE_LIMIT) {

        return "ABNORMAL";
    }

    return "NORMAL";
}

int main() {

    double temperature;
    double vibration;

    cout << "====================================\n";
    cout << "       EDGESENSE MONITORING\n";
    cout << "====================================\n";

    while (true) {

        cout << "\nEnter temperature (-1 to exit): ";
        cin >> temperature;

        if (temperature == -1) {
            break;
        }

        cout << "Enter vibration: ";
        cin >> vibration;

        string status = classifyMachine(
            temperature, vibration
        );

        cout << fixed << setprecision(2);

        cout << "\n--- MACHINE REPORT ---\n";
        cout << "Temperature: " << temperature << " C\n";
        cout << "Vibration: " << vibration << " mm/s\n";
        cout << "Machine Status: " << status << "\n";

        if (status == "ABNORMAL") {
            cout << "WARNING: Abnormal machine condition detected!\n";
        } else {
            cout << "Machine operating within model thresholds.\n";
        }
    }

    cout << "\nEdgeSense monitoring stopped.\n";

    return 0;
}