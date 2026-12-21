
#include <iostream>
#include <fstream>
#include <iomanip>
#include <random>
#include <chrono>
#include <thread>
#include <ctime>
#include <string>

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

string getTimestamp() {
    time_t now = time(nullptr);
    tm localTime;

    localtime_s(&localTime, &now);

    char buffer[30];
    strftime(buffer, sizeof(buffer), "%Y-%m-%d %H:%M:%S", &localTime);

    return buffer;
}

int main() {

    random_device rd;
    mt19937 generator(rd());

    normal_distribution<double> normalTemp(45.0, 5.0);
    normal_distribution<double> normalVibration(2.5, 0.6);

    normal_distribution<double> abnormalTemp(70.0, 8.0);
    normal_distribution<double> abnormalVibration(7.0, 1.5);

    uniform_real_distribution<double> chance(0.0, 1.0);

    ofstream logFile("sensor_log.csv", ios::app);

    if (!logFile.is_open()) {
        cerr << "Error: Could not open sensor_log.csv\n";
        return 1;
    }

    if (logFile.tellp() == 0) {
        logFile << "timestamp,temperature,vibration,status\n";
    }

    cout << "====================================\n";
    cout << "     EDGESENSE SENSOR SIMULATOR\n";
    cout << "====================================\n";

    cout << "Generating 20 simulated readings...\n\n";

    for (int i = 1; i <= 20; i++) {

        double temperature;
        double vibration;

        // Generate normal readings 80% of the time
        if (chance(generator) < 0.8) {
            temperature = normalTemp(generator);
            vibration = normalVibration(generator);
        }
        else {
            temperature = abnormalTemp(generator);
            vibration = abnormalVibration(generator);
        }

        string status = classifyMachine(temperature, vibration);

        string timestamp = getTimestamp();

        cout << fixed << setprecision(2);

        cout << "Reading " << i << "/20\n";
        cout << "Temperature: " << temperature << " C\n";
        cout << "Vibration: " << vibration << " mm/s\n";
        cout << "Status: " << status << "\n";

        if (status == "ABNORMAL") {
            cout << "WARNING: Abnormal condition detected!\n";
        }

        cout << "------------------------------------\n";

        logFile << timestamp << ","
                << temperature << ","
                << vibration << ","
                << status << "\n";

        logFile.flush();

        this_thread::sleep_for(chrono::seconds(1));
    }

    logFile.close();

    cout << "\nSimulation completed!\n";
    cout << "Sensor readings saved to sensor_log.csv\n";

    return 0;
}
