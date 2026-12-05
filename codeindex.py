# Five by five code 
# R1 A B C/K D E
# R2 F G H I J
# R3 L M N O P
# R4 Q R S T U
# R5 V W X Y Z
# Directions: Row then col | 2-

row1 = ['A', 'B', 'C', 'D', 'E']
row2 = ['F', 'G', 'H', 'I', 'J']
row3 = ['L', 'M', 'N', 'O', 'P']
row4 = ['Q', 'R', 'S', 'T', 'U']
row5 = ['V', 'W', 'X', 'Y', 'Z']

grid = [row1, row2, row3, row4, row5]

def num_to_letter(num1, num2):
    print(grid[num1-1][num2-1])
    return str(grid[num1-1][num2-1])

def letter_to_num(letter):
    cap_letter = letter.upper()
    row_ind=1
    col_ind=1
    for alpha in grid:
        if cap_letter == grid[row_ind-1][col_ind-1]:
            print(f"{row_ind}-{col_ind}")
            return str(f"{row_ind}-{col_ind}")
        else:
            row_ind += 1
            col_ind += 1

def line_to_num(line):
    cap_line = line.upper()
    fiveline = ""
    ind = 0
    for let in cap_line:
        if let == " ":
            fiveline += "| "
        fiveline += letter_to_num(let) #cant concatenate
        if line[ind+1] != None:
            fiveline += " "
        ind += 1
       
"""
letter_to_num("N")
num_to_letter(3,3)
"""
line_to_num("ashley king")
#1-1 4-3 2-3 3-1 1-5 5-4 | 1-3 2-4 3-3 2-2