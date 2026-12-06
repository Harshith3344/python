class IOstring:
    def __init__(self):
        self.string1=""

    def get_string(self):
        self.string1 = input("Enter a string:")

    def print_string(self):
        print(self.string1.upper())

string1 = IOstring()
string1.get_string()
string1.print_string()
