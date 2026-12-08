from typing import List, Tuple


def best_student(scores: List[Tuple[str, int]]) -> str:
    winner = ("", -1)
    for name, score in scores:
        if score > winner[1]:
            winner = name, score
    return winner[0]



# do not modify below this line
print(best_student([("Alice", 90), ("Bob", 80), ("Charlie", 70)]))
print(best_student([("Alice", 90), ("Bob", 80), ("Charlie", 100)]))
print(best_student([("Alice", 90), ("Bob", 100), ("Charlie", 70)]))
print(best_student([("Alice", 90), ("Bob", 90), ("Charlie", 80), ("David", 100)]))
