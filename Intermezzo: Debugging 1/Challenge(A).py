def get_most_common_letter(text):
    counter = {}
    # print(f"Counter is: {counter}")
    for char in text:
        # print(f"char: {char}")
        counter[char] = counter.get(char, 0) + 1
        # print(f"{char} appears {counter[char]} times")
    letter = sorted(counter.items(), key=lambda item: item[1])[-2][0] # <- changed second from 0 to 1 and third from 1 to 0, gives n. second index accesses from smallest to largest
    # counter.items() gives the key-value pairs from the dictionary
    # sorted(..., key=lambda item: item[1]) sorts pairs by SECOND part of each pair i.e. the count

    # print(f"Counter is {counter}")
    # print(f"items = {counter.items()}")
    # print(f"sorted items = sorted({counter.items()})")
    
    # print(f"letter is {letter}")
    return letter


print(f"""
Running:  get_most_common_letter("the roof, the roof, the roof is on fire!"))
Expected: o
Actual:   {get_most_common_letter("the roof, the roof, the roof is on fire!")}
""")

# sort the transactions
# sorted_transactions = sorted(transactions, key=lambda x: x["timestamp"])