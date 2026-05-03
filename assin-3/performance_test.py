import time
from sorting_algorithms import insertion_sort, merge_sort, quick_sort
from dataset_generator import generate_random, generate_sorted, generate_reverse

sizes = [1000, 5000, 10000]

def measure_time(sort_func, data):
    start = time.perf_counter()
    sort_func(data)
    end = time.perf_counter()
    return round(end - start, 6)

def run_tests():
    results = []
    for size in sizes:
        print(f"\nTesting size: {size}")
        datasets = {
            "Random": generate_random(size),
            "Sorted": generate_sorted(size),
            "Reverse": generate_reverse(size)
        }
        for name, func in [
            ("Insertion Sort", insertion_sort),
            ("Merge Sort", merge_sort),
            ("Quick Sort", quick_sort)
        ]:
            row = {"Algorithm": name, "Size": size}
            for dtype, data in datasets.items():
                time_taken = measure_time(func, data)
                row[dtype] = time_taken
            results.append(row)
    return results

def print_results(results):
    print("\nFinal Results:\n")
    print(f"{'Algorithm':<15}{'Size':<8}{'Random':<10}{'Sorted':<10}{'Reverse':<10}")
    for r in results:
        print(f"{r['Algorithm']:<15}{r['Size']:<8}{r['Random']:<10}{r['Sorted']:<10}{r['Reverse']:<10}")

def save_results(results):
    with open("results.txt", "w") as f:
        f.write("Algorithm\tSize\tRandom\tSorted\tReverse\n")
        for r in results:
            f.write(f"{r['Algorithm']}\t{r['Size']}\t{r['Random']}\t{r['Sorted']}\t{r['Reverse']}\n")

if __name__ == "__main__":
    results = run_tests()
    print_results(results)
    save_results(results)
