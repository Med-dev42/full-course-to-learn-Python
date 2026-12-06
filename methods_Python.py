#   string methods : are built-in functions that allow us to perform different operations on strings, 
#                    such as changing letter case, searching text, replacing characters, splitting strings and 
#                    checking string properties. Since strings are immutable in Python, 
#                    these methods return a new string instead of modifying the original one.

#example for test:
    #   capitalize()	Converts the first character to upper case
    #   casefold()	Converts string into lower case
    #   center()	Returns a centered string
    #   count()	Returns the number of times a specified value occurs in a string
    #   islower()	Returns True if all characters in the string are lower case
    #   upper()	Converts a string into upper case
    #   isdigit()	Returns True if all characters in the string are digits
    #   isascii()	Returns True if all characters in the string are ascii characters
    #   isalnum()	Returns True if all characters in the string are alphanumeric

hello = "hello world"
print(f"{hello.capitalize()}")