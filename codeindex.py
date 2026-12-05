# Five by five code 
# R1 A B C/K D E
# R2 F G H I J
# R3 L M N O P
# R4 Q R S T U
# R5 V W X Y Z
# Directions: Row then col | 2-

#Grid
grid = [
    ['A', 'B', 'C', 'D', 'E'],
    ['F', 'G', 'H', 'I', 'J'],
    ['L', 'M', 'N', 'O', 'P'],
    ['Q', 'R', 'S', 'T', 'U'],
    ['V', 'W', 'X', 'Y', 'Z']
]

#Functions
def num_to_letter(num1, num2):
    if num1-1 == 0 and num2-1 == 2:
        #print("C or K")
        return "(C/K)"
    else:
        #print(grid[num1-1][num2-1])
        return str(grid[num1-1][num2-1])

def letter_to_num(letter):
    cap_letter = letter.upper()
    row_ind=0
    col_ind=0
    for row in grid:
        col_ind=0
        for alpha in row:
            if cap_letter == grid[row_ind][col_ind]:
                row_ind += 1
                col_ind += 1
                #print(f"{row_ind}-{col_ind}")
                return str(f"{row_ind}-{col_ind}")
            elif cap_letter == "K":
                print("1-3")
                return "1-3"
            else:
                if col_ind == 4:
                    row_ind += 1
                else: 
                    col_ind += 1

def line_to_num(line):
    cap_line = line.upper()
    five_line = ""
    ind = 0
    for let in cap_line:
        if let == " ":
            five_line += "| "
        elif let == "K":
            five_line += str(letter_to_num("C")) + " "
        else:
            five_line += str(letter_to_num(let)) + " " #cant concatenate

        ind += 1

    #print(five_line)
    return five_line

# Function for numbers to line goes here
def num_to_line(nums):
    new_line = ""
    first_num = 0
    sec_num = 0

    for unit in nums:
        if is_number(unit) == True and first_num == 0:
            first_num = int(unit)
        elif is_number(unit) and first_num != 0:
            sec_num = int(unit)
            new_line += num_to_letter(first_num, sec_num)
            first_num = 0
            sec_num = 0
        elif unit == "-" or unit == " ":
            continue
        elif unit == "|":
            new_line += " "
    
    print(new_line)
    return new_line
        

#for num to line function, check if number
def is_number(text):
    try:
        float(text)
        return True
    except ValueError:
        return False

       
"""print(grid[0][2])
print("Letter to Number: " + letter_to_num("R"))
print("Number to Letter: " + num_to_letter(1,3))
"""
print(line_to_num("ashley king"))

num_to_line("1-1 4-3 2-3 3-1 1-5 5-4 | 1-3 2-4 3-3 2-2")
#1-1 4-3 2-3 3-1 1-5 5-4 | 1-3 2-4 3-3 2-2