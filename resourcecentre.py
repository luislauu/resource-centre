def count_available(items):
    count = 0
    for item in items:
        if item[2] == "Yes":
            count = count + 1
    return count