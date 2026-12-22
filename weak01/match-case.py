num_1 = float(input("请输入第一个数"))
num_2 = float(input("请输入第二个数"))
oper = input()
match oper:
    case "+":
        print(f"{num_1}+{num_2} = {num_1 + num_2}")
    case "-":
        print(f"{num_1}-{num_2} = {num_1 - num_2}")
    case "*":
        print(f"{num_1}*{num_2} = {num_1 * num_2}")
    case "/"if num_2 !=0:
        print(f"{num_1}/{num_2} = {num_1 / num_2}")
    case _:
        print("请重新输入") 
          