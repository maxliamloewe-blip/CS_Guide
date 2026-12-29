# 03. Parameters 

def greeding(greet,name):
    return "{} {}".format(greet,name)

print(greeding("Hello","Tom"))

def greeding_2(greet = "Hello",name = "Ben"):
    return "{} {}".format(greet,name)

print(greeding_2())

# Parameters allow you to add variables inside functions ( Line 3 - 11 ).

# Variables need to be added in the definition ( Line 3 & 8 ) and with .format() inside the function ( Line 4 & 9 ).

# Variables value need to be added in the function or when executing ( Line 3 - 11 ).