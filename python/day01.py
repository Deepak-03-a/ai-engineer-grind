# number = [0]

# if number:
#     print("has elements")
# else:
#     print("empty")    



# x = ""

# if x is None:
#     print("None")
# elif not x:
#     print("empty")
# else:
#     print("has elements")

# | Value  | `x is None` | `not x` | Result                        |
# | ------ | ----------- | ------- | ----------------------------- |
# | `None` | True        | True    | "None" (first condition wins) |
# | `[]`   | False       | True    | "Empty"                       |
# | `0`    | False       | True    | "Empty"                       |
# | `[0]`  | False       | False   | "Has value"                   |
x = None

if not x:
    print("empty")      
else:
    print("has elements")