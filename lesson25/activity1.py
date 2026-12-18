class myclass:
    __privatevar = 27
    def __privmeth(self):
        print("I am in the class")

    def hello(self):
        print(myclass.__privatevar)

foo = myclass()
foo.hello()
foo.__privmeth()