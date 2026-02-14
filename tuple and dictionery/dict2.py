scores = {
    "Ali": 85,
    "Mekaal": 92,
    "Charlie": 78,
    "Diana": 95,
    "Erik": 88
}


def find_best():
   
    return max(scores, key=scores.get)

print("Top student:", find_best())