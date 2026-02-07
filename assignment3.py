import random
import time

#Randomized Quicksort Implementation
def randomized_quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = random.choice(arr)
    less = [x for x in arr if x < pivot]
    equal = [x for x in arr if x == pivot]
    greater = [x for x in arr if x > pivot]
    return randomized_quick_sort(less) + equal + randomized_quick_sort(greater)
#Deterministic Quicksort Implementation
def deterministic_quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[0]
    less = [x for x in arr[1:] if x < pivot]
    greater = [x for x in arr[1:] if x >= pivot]
    return deterministic_quick_sort(less) + [pivot] + deterministic_quick_sort(greater)

#Hash Table with Chaining Implementation
class HashTable:
    def __init__(self, size=10):
        self.table = [[] for _ in range(size)]
        self.size = size

    def _hash(self, key):
        return hash(key) % self.size 

    def insert(self, key, value):
        index = self._hash(key)
        for i, (k, v) in enumerate(self.table[index]):
            if k == key:
                self.table[index][i] = (key, value)
                return
        self.table[index].append((key, value))

    def search(self, key):
        index = self._hash(key)
        for k, v in self.table[index]:
            if k == key:
                return v
        return None 

    def delete(self, key):
        index = self._hash(key)
        for i, (k, v) in enumerate(self.table[index]):
            if k == key:
                del self.table[index][i]
                return True
        return False

    def resize(self):
        new_size = self.size * 2
        new_table = [[] for _ in range(new_size)]
        for bucket in self.table:
            for key, value in bucket:
                new_index = hash(key) % new_size
                new_table[new_index].append((key, value))
        self.table = new_table
        self.size = new_size

#Example usage of Randomized Quicksort and Deterministic Quicksort
def test_quick_sort():
    arr = [10, 7, 8, 9, 1, 5]
    #Measure time for Randomized Quicksort
    start_time = time.time()
    sorted_arr = randomized_quick_sort(arr)
    print("Randomized Quicksort result:", sorted_arr)
    print("Randomized Quicksort time:", time.time() - start_time)
    #Measure time for Deterministic Quicksort
    start_time = time.time()
    sorted_arr = deterministic_quick_sort(arr)
    print("Deterministic Quicksort result:", sorted_arr)
    print("Deterministic Quicksort time:", time.time() - start_time)
#Example usage of Hash Table
def test_hash_table():
    hash_table = HashTable()
    #Inserting elements
    hash_table.insert("name", "Alice")
    hash_table.insert("age", 30)
    print("Name in hash table:", hash_table.search("name"))
    print("Age in hash table:", hash_table.search("age"))
    #Deleting an element
    hash_table.delete("age")
    print("Age after deletion:", hash_table.search("age"))
# Running the tests
if __name__ == "__main__":
    print("Testing Quicksort Algorithms:")
    test_quick_sort()
    print("\nTesting Hash Table:")
    test_hash_table()
