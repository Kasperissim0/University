/* Part of 051024 ADS1
   University of Vienna
   Author: Sagar Kale, earlier version updated with help of ChatGPT (OpenAI), 2026
   NOTE: THE MAIN PURPOSE OF THIS CODE IS DEMONSTRATION OF DATA STRUCTURE
   CONCEPTS. THIS CODE MAY NOT NECESSARILY SHOW BEST SOFTWARE ENGINEERING
   PRACTICES!
*/

#include "answer.h"
#include <iostream>
#include <utility>

using namespace std;

void radix_sort(int arr[], int n) {
    if (n <= 0)
        return;

    int max_val = arr[0];

    for (int i = 1; i < n; ++i) {
        if (arr[i] > max_val) {
            max_val = arr[i];
        }
    }

    // Question 1
    constexpr int DIGITS_USED = 10; int *temp = new int[DIGITS_USED * n], *saved = new int[DIGITS_USED], tracker = 0;
    const auto clear = [&]() { for(int i = 0; i < DIGITS_USED; ++i) saved[i] = 0; };

    for (long long current = 1; current <= max_val; current *= 10) { clear(); tracker = 0;
        for (int i = 0; i < n; ++i) {
            const int digit = (arr[i] / current) % DIGITS_USED;
            temp[(digit * n) + saved[digit]++] = arr[i];
        }
        for (int i = 0; i < DIGITS_USED; ++i) {
            for (int k = 0; k < saved[i]; ++k) {
                arr[tracker++] = temp[(i * n) + k];
            }
        }
        for (int i = 0; i < n; ++i) cout << (i == 0 ? "" : " ") << arr[i]; cout << endl;
    }
    delete[] temp; delete[] saved;
}

int partition(int arr[], int i, int k) {
    int tail1 = i - 1;
    for (int tail2 = i; tail2 < k; ++tail2) {
        if (arr[tail2] < arr[k]) {
            std::swap(arr[tail1 + 1], arr[tail2]);
            ++tail1;
        }
    }
    std::swap(arr[tail1 + 1], arr[k]);
    return tail1 + 1;
}

int mystery(int arr[], int n, int k) {
    int i = 0;
    int j = n - 1;

    while (i < j) {
        int p = partition(arr, i, j);

        if (p == k - 1)
            return arr[p];

        if (p < k - 1) {
            // Question 2
            i = p + 1;
        } else {
            // Question 3
            j = p - 1;
        }
    }

    return arr[i];
}