l=[2,3,4,5,6]
value=int(input("enter value"))
if value in l:
    print(f"value{value} found in list.")
else:
    raise ValueError(f"value {value}not found in list.")
