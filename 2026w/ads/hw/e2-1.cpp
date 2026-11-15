#include <iostream>
#include <ostream>
#include <vector>
#include <random>
#include <cassert>
#include <ctime>

class my_vector {
  int capacity = 0, size = 0, *data = nullptr;

public:
  explicit my_vector(int capacity) : capacity{capacity > 0 ? capacity : 2}, data{new int[this->capacity]} {}
  int get_size() {
    return size;
  }
  int get(int index) {
    return data[index];
  }
  void push_back(int val) {
    // std::clog << "start adding" << std::endl;
    if (size == capacity) {
      // std::clog << "reallocating" << std::endl;
      const auto savedElements = this->capacity;
      auto newData = new int[capacity *= 2];

      for (int i = 0; i < savedElements; ++i)
        newData[i] = data[i];

        delete[] data; data = newData;
    }
    // std::clog << "assigning" << std::endl;
    data[size++] = val;
    // std::clog << "assigned" << std::endl;
  }
  ~my_vector() {
    delete[] this->data;
  }
};

void randomized_tests(int num_tests, int max_size, int max_value) {
  std::mt19937 rng(std::time(nullptr));
  std::uniform_int_distribution<int> size_dist(1, max_size);
  std::uniform_int_distribution<int> value_dist(0, max_value);

  for (int test = 0; test < num_tests; ++test) {
    my_vector dyn_dataay{1};
    std::vector<int> reference;

    int size = size_dist(rng);

    std::cout << "Test " << test + 1 << ": Size " << size << std::endl;

    // Push random values
    for (int i = 0; i < size; ++i) {
      int value = value_dist(rng);
      dyn_dataay.push_back(value);
      // std::clog << "custom added" << std::endl;
      reference.push_back(value);
      // std::clog << "std added" << std::endl;

      // std::clog << i  << " of " << size << " added" << std::endl;

      // Verify size after each push
      assert(dyn_dataay.get_size() == reference.size());

      // std::clog << i  << " of " << size << " checked" << std::endl;
    }

    // std::clog << "\nstart verifying " << std::endl;

    // Verify all elements
    for (int i = 0; i < size; ++i) {
      assert(dyn_dataay.get(i) == reference[i]);

      // std::clog << "verified" << std::endl;
    }

    std::cout << "Test " << test + 1 << " passed!" << std::endl << std::endl;
  }
}

int main() {
  int num_tests = 10;
  int max_size = 20000;
  int max_value = 100;

  randomized_tests(num_tests, max_size, max_value);

  std::cout << "All tests passed successfully!" << std::endl;
  return 0;
}
