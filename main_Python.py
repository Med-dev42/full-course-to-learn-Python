# __main__: we will use it for call main function.
#               sometimes, we need create local variables (in main func)
#               or testing part form me code, this is edia main function! 


# if you create any variable in "if __main__" this variable is global
# this ine issue form a lot problem if you use if checck only!


# You may ask: "why not call main() directly, without the if?"
# Because if another file imports this one, main() would run
# automatically. With the check, it runs only when this file
# is executed directly.


# example:
def main():
    print("this function is working in main file!!")

if __name__ == "__main__":
    main()


# Why do we use dunder (double underscore) names?
# They are special names defined by the Python language itself,
# not normal names created by us. This avoids conflicts with
# our own variables (for example: name vs __name__).