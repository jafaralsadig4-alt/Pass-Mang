class Command:
    def __init__(self,func,arg):
        self.func = func #string
        self.arg = arg #list consisting of only strings (initially)
    @staticmethod
    def parse(command): #function that parses the user command
        parsed_comm = command.split(" ",1)
        func = parsed_comm[0]
        arg = parsed_comm[1].split(" ")
        return Command(func,arg)

