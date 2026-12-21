#include <iostream>
#include <string>
using namespace std;

int main(int argc, char* argv[]) {

    if (argc != 3) {
        cerr << "Usage: edgesense_predict <temperature> <vibration>\n";
        return 1;
    }

    double temperature = stod(argv[1]);
    double vibration = stod(argv[2]);

    const double VIBRATION_LIMIT = 4.1191182136535645;
    const double TEMPERATURE_LIMIT = 62.329030990600586;

    if (vibration > VIBRATION_LIMIT ||
        temperature > TEMPERATURE_LIMIT) {

        cout << "ABNORMAL";

    } else {

        cout << "NORMAL";
    }

    return 0;
}