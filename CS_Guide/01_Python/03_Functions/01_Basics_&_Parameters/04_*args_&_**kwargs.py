# 04. *args & **kwargs

def student(*args, **kwargs):
    return args, kwargs

courses = ("Math", "Physics", "Informatics")
student_info = {"name": "Ben", "age": 18, "favourite_subject": "Informatics"}

print(student(*courses,**student_info))

# *args ( arguments ) properly catch tuples, lists and sets ( Line 6 & 9 ).

# **kwargs ( keyboard arguments ) properly catch dictionaries ( Line 7 & 9 ).

# The stars * & ** always need to be typed at the definition ( Line 3 ) & when executing ( Line 9 ).

# args & kwargs can be switched with the name of list... , for instance (*courses, **student_info) ( Line 3 & 4 ).