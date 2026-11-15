#include <cstdlib>
#include <ctime>
#include <iostream>

int merge_and_count(int arr[], const int start, const int pivot, const int end) {
  const int size = end - start + 1; int *temp = new int[size];
  int tracker = 0, head1 = start, head2 = pivot + 1, count = 0;

  while (head1 <= pivot or head2 <= end) {
    int next = 0;

    if (head1 <= pivot and head2 <= end) {
      if (arr[head1] <= arr[head2]) next = arr[head1++]; 
      else {                        next = arr[head2++];
        count += pivot - head1 + 1;
      }
    }
   else {
      if (head1 <= pivot)            next = arr[head1++];
      else                           next = arr[head2++];
    }
    temp[tracker++] = next;
  }

  for (int index = 0; index < size; ++index) 
    arr[start + index] = temp[index];
  delete[] temp; return count;
}
int merge_sort_inversions(int arr[], const int start, const int end) {
  if (start == end) return 0; const int pivot = (start + end) / 2;

  return merge_sort_inversions(arr, start, pivot) 
         + merge_sort_inversions(arr, pivot + 1, end) 
         + merge_and_count(arr, start, pivot, end);
}
int naive_inversions(const int arr[], const int &n) {
  int count = 0;

  for (int i = 0; i < n; ++i)
    for (int j = i + 1; j < n; ++j)
      if (arr[i] > arr[j])
        count++;
  return count;
}
void fill_random(int arr[], int n, int max_val = 100) {
  for (int i = 0; i < n; ++i)
    arr[i] = std::rand() % max_val;
}

int main() {
  const int n = 21; int arr[n], arr_copy[n];

  for (int t = 0; t < 1000; ++t) {
    fill_random(arr, n); for (int i = 0; i < n; ++i) arr_copy[i] = arr[i];
      int n1 = naive_inversions(arr, n),  n2 = merge_sort_inversions(arr_copy, 0, n - 1);

      if (n1 != n2) {
        std::cout << "Mismatch found!\n";
        return 0;
      }
  }
  std::cout << "All tests passed!\n";
  return 0;
}