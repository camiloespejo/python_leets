roman = "MCMXCIV"

mapx = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
letters = list(roman)
total: int = 0
index = 0
while index < len(letters):
    value = 0
    if index < len(letters) - 1:
        if letters[index] == "I" and letters[index + 1] == "V":
            value = 4
            total = total + value
            index = index + 2
            continue

        if letters[index] == "I" and letters[index + 1] == "X":
            value = 9
            total = total + value
            index = index + 2
            continue

        if letters[index] == "X" and letters[index + 1] == "L":
            value = 40
            total = total + value
            index = index + 2
            continue

        if letters[index] == "X" and letters[index + 1] == "C":
            value = 90
            total = total + value
            index = index + 2
            continue

        if letters[index] == "C" and letters[index + 1] == "D":
            value = 400
            total = total + value
            index = index + 2
            continue

        if letters[index] == "C" and letters[index + 1] == "M":
            value = 900
            total = total + value
            index = index + 2
            continue

    value = int(mapx.get(letters[index]) or 0)
    total = total + value
    index = index + 1

print(total)
