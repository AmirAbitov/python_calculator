is_running = True


while is_running:
    user_input = input("write the expression (q to quit): ").lower().strip()
    if user_input == "q":
        print("Bye!")
        is_running = False
    found = False
    for expression in ["+", "-", "*", "/"]:
        if expression in user_input:
            found = True
            stored_exp = (expression)
            the_numbers = user_input.split(expression)
            left_num = float(the_numbers[0])
            right_num = float(the_numbers[1])
            if stored_exp == "+":
                print(left_num + right_num)
            elif stored_exp == "-":
                print(left_num - right_num)
            elif stored_exp == "*":
                print(left_num * right_num)
            elif stored_exp == "/":
                print(left_num / right_num)
            break
    if found == False:
        print("invalit data")
