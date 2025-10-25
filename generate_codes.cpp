#include <iostream>
#include <fstream>
#include <string>
#include <random>
#include <vector>
#include <thread>
#include <mutex>
#include <condition_variable>

std::mutex mtx;
std::condition_variable cv;
bool ready = false;

std::string generate_code() {
    const std::string charset = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789";
    std::random_device rd;
    std::mt19937 gen(rd());
    std::uniform_int_distribution<> dis(0, charset.size() - 1);

    std::string code;
    for (int i = 0; i < 4; ++i) {
        code += charset[dis(gen)];
        code += '-';
    }
    code.pop_back(); 
    return code;
}

void generate_codes(int num_codes, std::vector<std::string>& codes) {
    for (int i = 0; i < num_codes; ++i) {
        codes.push_back(generate_code());
    }
    {
        std::lock_guard<std::mutex> lock(mtx);
        ready = true;
    }
    cv.notify_one();
}

int main() {
    int num_codes = 1000000; 
    std::vector<std::string> codes;

    std::thread generator(generate_codes, num_codes, std::ref(codes));
    {
        std::unique_lock<std::mutex> lock(mtx);
        cv.wait(lock, []{ return ready; });
    }
    generator.join();

    
    std::ofstream outfile("google_play_codes.txt");
    for (const auto& code : codes) {
        outfile << code << "\n";
    }
    outfile.close();

std::system("john --wordlist=google_play_codes.txt --format=raw-md5 --rules --fork=8");   

    return 0;
}

