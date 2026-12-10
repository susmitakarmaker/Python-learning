# User define function
# 2 parameter:
def add(x,y):
  sum = x+y
  print(sum)
add(20,70)
add(50,60)

# 3 parameter:
def addition(x,y,z):
  sum = x+y+z
  print(sum)
addition(30,50,40)

# fahrenheit_to_celsius
def fahrenheit_to_celsius(fahrenheit):
  return (fahrenheit - 32) * 5 / 9

print(fahrenheit_to_celsius(77))
print(fahrenheit_to_celsius(95))
print(fahrenheit_to_celsius(50))

# Function Arguments:
def my_function(fname):
  print(fname + " Refsnes")

my_function("Emil")
my_function("Tobias")
my_function("Linus")
