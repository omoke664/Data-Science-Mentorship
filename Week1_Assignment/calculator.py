def calculator():
  #select number (x, y)
  x = int(input("Enter a number:"))
  y = int(input("Enter another number: "))

  """
   Operations:
  - add (x + y)
  - subtract (x - y)
  - divide (x / y)
  - multiply
  - power (x ** y)
  - modulus (x % y)
  - floor division (x // y)
  """
  def add(x,y):
    return x + y

  def subtract(x,y):
    return x - y

  def divide(x,y):
    return x / y

  def multiply(x,y):
    return x * y

  def power(x,y):
    return x ** y

  def modulus(x,y):
    return x % y

  def floor_division(x,y):
    return x // y

  ##Select an Operation
  choice = input(("Choose operation: [add,subract,divide, multiply, modulus, power, floor division]"))
  if choice.lower() == "add":
    print(f"{x} + {y} = {add(x,y)}")
  elif choice.lower() == "subtract":
    print(f"{x} - {y} = {subtract(x,y)}")
  elif choice.lower() == "divide":
    print(f"{x} / {y} = {divide(x,y)}")
  elif choice.lower() == "multiply":
    print(f"{x} * {y} = {multiply(x,y)}")
  elif choice.lower() == "power":
    print(f"{x} ** {y} = {power(x,y)}")
  elif choice.lower() == "modulus":
    print(f"{x} % {y} = {modulus(x,y)}")
  elif choice.lower() == "floor division":
    print(f"{x} // {y} = {floor_division(x,y)}")
  else:
    print("Invalid Input. Select from {add, subtract, multiply, modulus, power, floor division}")

if __name__ == "__main__":
  calculator()

