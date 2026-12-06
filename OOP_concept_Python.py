# OOP: Object-Oriented Programming.
#      We use it to group data (attributes) and functions
#      (methods) together in one class. The class is a template,
#      and we create many objects from it.

  class Format:
    def play_list(self, age: int, country: str, res: bool) -> None:
          if (res):
            print(f"your age is {age} and your country is {country}, this is cool!")
        else:
              print(f"sorry but your country is {country} ,sorry but this is sooo bad :(")
    def fu  ll_style(self, age: int, country: str, res: bool) -> None:
        self.play_list(age, country, res)

if __name__ == "__main__":
    fmt = Format()
    fmt.full_style(25, "Morocco", True)
    fmt.full_style(25, "Morocco", False)
    name = "world"

#if you want to create class empty you only need to use this:

# class name:
#      pass
 
 # having an empty class definition like this,
 # would raise an error without the pass statemen