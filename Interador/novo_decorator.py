from decorator import my_decorator, uppercase_decorator, split_string

@my_decorator
def my_function():
    print("Dentro da função")

my_function()

@uppercase_decorator
def text():
    return "Hello WOrld"

print(text())

@split_string
def example():
    return "Aprendendo Python e criando decorators"

print(example())
