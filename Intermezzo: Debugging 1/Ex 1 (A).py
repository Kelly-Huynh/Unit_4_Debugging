def say_hello(name):
    return f"hello {name}" # <- missing 'f'


# Intended output:
#
# > say_hello("kay")
# => "hello kay"

print(say_hello("kay"))