#include <iostream>
#include <fstream>
#include <string>
#include <ctime>

void logMessage(const std::string& message) {
    std::ofstream logFile("chat_log.txt", std::ios::app);
    if (logFile.is_open()) {
        std::time_t now = std::time(nullptr);
        logFile << std::ctime(&now) << ": " << message << std::endl;
        logFile.close();
    }
}

int main() {
    std::string message;
    std::cout << "Enter message to log: ";
    std::getline(std::cin, message);
    logMessage(message);
    std::cout << "Message logged." << std::endl;
    return 0;
}