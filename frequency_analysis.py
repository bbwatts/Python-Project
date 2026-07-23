#this program performs frequency analysis on a list of survey responses, providing insights into the frequency of each item, the count of unique items, and the top N most frequent items.
from typing import List, Dict, Set, Tuple
#Start with a list of items that represents survey responses
foods: List[str] = ["pizza", "burger", "salad", "pizza", "sushi", "burger", "pasta", "salad", "pizza"]
#Write a function that takes the list and returns a dictionary where keys are items and values are their frequencies

def get_frequencies(item_list: List[str]) -> Dict[str, int]:
    """This function takes a list of items and returns a dictionary where the keys are the unique items and the values are their corresponding frequencies in the list."""
    frequency_dict: Dict[str, int] = {}
    for item in item_list:
        frequency_dict[item] = frequency_dict.get(item, 0) + 1
    return frequency_dict

#Write a function that returns a set of unique items from the list
def get_unique_items(item_list: List[str]) -> Set[str]:
    """This function takes a list of items and returns a set containing the unique items from that list."""
    return set(item_list)

#Write a function that returns the top N most frequent items using dictionary items and tuple unpacking
def get_top_items(item_list: Dict[str, int], n: int) -> List[Tuple[str, int]]:
    """This function takes a dictionary of item frequencies and an integer n, and returns a list of the top n most frequent items as tuples of (item, frequency)."""
    sorted_items: List[Tuple[str, int]] = sorted(item_list.items(), key=lambda x: x[1], reverse=True)[:n]
    return sorted_items

#Print a clear, readable summary that shows frequencies, unique item count, and top results
def print_summary() -> None:
    """This function prints a summary of the frequency analysis, including the frequency of each item, the count of unique items, and the top N most frequent items."""
    frequencies = get_frequencies(foods)
    unique_items = get_unique_items(foods)
    top_n = 6
    top_items = get_top_items(frequencies, top_n)

    print("Frequency Analysis Summary:")
    print("----------------------------")
    print("Frequencies:")
    for item, freq in frequencies.items():
        print(f"{item}: {freq}")
    
    print("\nUnique Item Count:", len(unique_items))
    
    print("\nTop", top_n, "Most Frequent Items:")
    for item, freq in top_items:
        print(f"{item}: {freq}")
#Include a short comment at the top of your file explaining what the program does
if __name__ == "__main__":
    print_summary()