#include <cstdlib>
#include <print>
#include <format>
#include <vector>
#include <string>
#include <cctype>
#include <algorithm>
using namespace std;

constexpr auto SHOW_INVALID_ENTRIES = false;

auto mergeSubarray(vector<int> &subArray, const int start, const int split, const int end) {
  vector<int> result; int leftIndex = start, rightIndex = split + 1;

  while (((leftIndex <= split) or (rightIndex <= end))) 
    result.push_back(
    subArray.at(
      (
          (
            (rightIndex > end) or
            (
              (leftIndex <= split) and (subArray.at(leftIndex) <= subArray.at(rightIndex))
            )
          ) ? leftIndex : rightIndex
        )++
      )
    );
  for (int i = 0; i <= (end - start); ++i)
    subArray.at(start + i) = result.at(i); 
  return subArray;
}
auto mergeSort(vector<int> &list, const int start, const int end) { 
  if (start >= end) return list; const int pivot = (start + end) / 2;

  mergeSort(list, start, pivot), mergeSort(list, (pivot + 1), end);
  return mergeSubarray(list, start, pivot, end);
}
auto mergeSort(vector<int> &list) {
  return (list.empty() ? list : mergeSort(list, 0, list.size() - 1));
}
int main(int n, char** args) { if (n != 2) { println(R"(Usage: {} "n_1 n_2 ... n_k")", args[0]); return EXIT_FAILURE; }
  const string input = args[1]; string buffer; vector<int> list; const auto addEntry = [&]() {
    if (!buffer.empty()) {
      try         { list.push_back(stoi(buffer)); } 
      catch (...) { if (SHOW_INVALID_ENTRIES) println(R"(Skipping Invalid Entry "{}")", buffer); }
    } buffer.clear();
  };
  for (const auto &token : input) {
    if (isspace(token)) addEntry();
    else                buffer += token;
  } addEntry();

  println("Input:  {}", list);
  mergeSort(list), list.erase(std::unique(list.begin(), list.end()), list.end());
  println("Output: {}", list);
  return EXIT_SUCCESS;
}