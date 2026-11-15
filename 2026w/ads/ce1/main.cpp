/* Part of 051024 ADS1
   University of Vienna
   Author: Sagar Kale, earlier version updated with help of ChatGPT (OpenAI), 2026
   NOTE: THE MAIN PURPOSE OF THIS CODE IS DEMONSTRATION OF DATA STRUCTURE
   CONCEPTS. THIS CODE MAY NOT NECESSARILY SHOW BEST SOFTWARE ENGINEERING
   PRACTICES!
*/

#include "answer.h"
#include <chrono>
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>

using namespace std;

string rtrim(const string &s) {
    size_t end = s.find_last_not_of(" \t\r");
    if (end == string::npos)
        return "";
    return s.substr(0, end + 1);
}

string strip_trailing_spaces(const string &text) {
    istringstream in(text);
    ostringstream out;
    string line;
    bool first = true;
    while (getline(in, line)) {
        if (!first)
            out << '\n';
        out << rtrim(line);
        first = false;
    }
    return out.str();
}

string *split_expected_tests(const string &content, int capacity, int &count) {
    string *tests = new string[capacity];
    count = 0;
    istringstream in(content);
    string line;
    string block;

    while (getline(in, line)) {
        if (rtrim(line).empty()) {
            if (!block.empty() && count < capacity) {
                tests[count++] = strip_trailing_spaces(block);
                block.clear();
            }
        } else {
            block += line + '\n';
        }
    }

    if (!block.empty() && count < capacity)
        tests[count++] = strip_trailing_spaces(block);

    return tests;
}

string read_file(ifstream &file) {
    stringstream buffer;
    buffer << file.rdbuf();
    return buffer.str();
}

int main() {
    ifstream radix_tests_file("tests.txt");
    ifstream radix_expected_file("expected_output.txt");
    ifstream mystery_tests_file("mystery_tests.txt");
    ifstream mystery_expected_file("mystery_expected_output.txt");

    if (!radix_tests_file.is_open() || !radix_expected_file.is_open() ||
        !mystery_tests_file.is_open() || !mystery_expected_file.is_open()) {
        cerr << "Error: Could not open one or more test files.\n";
        return 1;
    }

    int radix_test_count;
    if (!(radix_tests_file >> radix_test_count)) {
        cerr << "Error: Invalid tests.txt format.\n";
        return 1;
    }

    int mystery_test_count;
    if (!(mystery_tests_file >> mystery_test_count)) {
        cerr << "Error: Invalid mystery_tests.txt format.\n";
        return 1;
    }

    int radix_expected_count;
    string *radix_expected = split_expected_tests(read_file(radix_expected_file), radix_test_count,
                                                  radix_expected_count);
    if (radix_expected_count != radix_test_count) {
        cerr << "Warning: expected_output.txt has " << radix_expected_count
             << " blocks, but tests.txt says " << radix_test_count << " tests.\n";
    }

    string *mystery_expected = new string[mystery_test_count];
    for (int t = 0; t < mystery_test_count; ++t) {
        if (!(mystery_expected_file >> mystery_expected[t])) {
            cerr << "Error: Missing expected result for mystery test " << t + 1 << ".\n";
            delete[] radix_expected;
            delete[] mystery_expected;
            return 1;
        }
    }

    auto start_time = chrono::high_resolution_clock::now();

    for (int t = 1; t <= radix_test_count; ++t) {
        int n;
        if (!(radix_tests_file >> n) || n < 0) {
            cerr << "Error: Missing or invalid array size for radix test " << t << ".\n";
            delete[] radix_expected;
            delete[] mystery_expected;
            return 1;
        }

        int *arr = new int[n];
        for (int i = 0; i < n; ++i) {
            if (!(radix_tests_file >> arr[i])) {
                cerr << "Error: Missing array element for radix test " << t << ".\n";
                delete[] arr;
                delete[] radix_expected;
                delete[] mystery_expected;
                return 1;
            }
        }

        ostringstream student_out;
        streambuf *old_buf = cout.rdbuf(student_out.rdbuf());
        radix_sort(arr, n);
        cout.rdbuf(old_buf);

        string student_output = strip_trailing_spaces(student_out.str());
        string expected_output = t - 1 < radix_expected_count ? radix_expected[t - 1] : "";
        delete[] arr;

        if (student_output != expected_output) {
            cout << "Radix sort test " << t << " failed.\n";
            cout << "Expected output:\n" << expected_output << "\n";
            cout << "Got output:\n" << student_output << "\n";
            delete[] radix_expected;
            delete[] mystery_expected;
            return 1;
        }
    }
    cout << "All " << radix_test_count << " radix sort tests passed.\n";

    for (int t = 1; t <= mystery_test_count; ++t) {
        int n;
        int k;
        if (!(mystery_tests_file >> n >> k) || n <= 0 || k < 1 || k > n) {
            cerr << "Error: Missing or invalid n/k for mystery test " << t << ".\n";
            delete[] radix_expected;
            delete[] mystery_expected;
            return 1;
        }

        int *arr = new int[n];
        for (int i = 0; i < n; ++i) {
            if (!(mystery_tests_file >> arr[i])) {
                cerr << "Error: Missing array element for mystery test " << t << ".\n";
                delete[] arr;
                delete[] radix_expected;
                delete[] mystery_expected;
                return 1;
            }
        }

        int result = mystery(arr, n, k);
        delete[] arr;

        if (to_string(result) != mystery_expected[t - 1]) {
            cout << "Mystery test " << t << " failed (n=" << n << ", k=" << k << ").\n";
            cout << "Expected: " << mystery_expected[t - 1] << '\n';
            cout << "Got: " << result << '\n';
            delete[] radix_expected;
            delete[] mystery_expected;
            return 1;
        }
    }
    cout << "All " << mystery_test_count << " mystery tests passed.\n";

    auto end_time = chrono::high_resolution_clock::now();
    double elapsed = chrono::duration<double>(end_time - start_time).count();
    cout << "Total execution time: " << elapsed << " seconds.\n";

    delete[] radix_expected;
    delete[] mystery_expected;
    return 0;
}
