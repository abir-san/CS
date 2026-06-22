numbers = {
    "2":"10",
    "3":"11"
}
print("2+3")

def XOR_gate(param1, param2):
    if param1 == 1 and param2 == 1:
        return 0
    elif param1 == 0 and param2 == 1:
        return 1
    elif param1 == 1 and param2 == 0:
        return 1
    elif param1 == 0 and param2 == 0:
        return 0
    
def AND_gate(param1, param2):
    if param1 == 1 and param2 == 1:
        return 1
    elif param1 == 0 and param2 == 1:
        return 0
    elif param1 == 1 and param2 == 0:
        return 0
    elif param1 == 0 and param2 == 0:
        return 0

def OR_gate(param1, param2):
    if param1 == 1 and param2 == 1:
        return 1
    elif param1 == 0 and param2 == 1:
        return 1
    elif param1 == 1 and param2 == 0:
        return 1
    elif param1 == 0 and param2 == 0:
        return 0

print("1st Column")


digit_1 = numbers["2"][1]
digit_2 = numbers["3"][1]

S1 = XOR_gate(int(digit_1), int(digit_2))
C1 = AND_gate(int(digit_1), int(digit_2))
print(f"SUM: {S1} CARRY: {C1}")


print("2nd Column")


digit_1 = numbers["2"][0]
digit_2 = numbers["3"][0]

S2 = XOR_gate(int(digit_1), int(digit_2))
C2 = AND_gate(int(digit_1), int(digit_2))
print(f"SUM: {S2} CARRY: {C2}")

Step_2 = S2 + C1
print(f"The Second Step was {Step_2}")

Step_3 = OR_gate(int(Step_2), int(C2))
print(f"The Third Step was {Step_3}")

x=str(S1) + str(Step_2) + str(Step_3)
print(x)
def convert_to_decimal(example):
    decimal_value = 0
    base = 1
    
    while example > 0:
        remainder = example % 10
        decimal_value = decimal_value + (remainder * base)
        base = base * 2
        example = example // 10
        
    return decimal_value

final = convert_to_decimal(int(x))
print(f"Coverting {x} into decimal is {final}")


