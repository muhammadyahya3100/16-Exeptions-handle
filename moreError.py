try:
    num1,num2 = eval(input("Enter two numbers seprated with comma. (: )"))
    result = num1/num2
    print("Result = ",result)
except SyntaxError as ex:
    print("syntax Exeption:",ex)
except ValueError as ex:
    print("Value Exeption:",ex)
except ZeroDivisionError as ex:
    print("Zero Division Exeptioon:",ex)
except:
    print("Invalid number")
finally:
    print("Good Bye! (: )")
