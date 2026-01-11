def invalid_pattern(value: int) -> int:
    strvalue = str(value)

    # odd length values are considered invalid for this pattern
    if len(strvalue) % 2 == 1:
        print("Invalid Length")
        return 0

    lefhalf = strvalue[0:len(strvalue) // 2]
    righthalf = strvalue[len(strvalue) // 2 : len(strvalue)]

    # if right half is non-zero and left half is divisible by right half,
    # return the original value, otherwise return 0
    
    try:
        if int(righthalf) != 0 and int(lefhalf) / int(righthalf) == 1:
            print(value)
            return int(value)
    except Exception :
        return 0
    # ensure an int is always returned
    return 0


if __name__ == "__main__": 
    result: int = 0

    

    for i in range(1188511880, 1188511890):
        result += invalid_pattern(i)
    print(f"Result: {result}")


