import package

#dictionary where usernames and account objects are temporarily stored in.
saved_accounts = {"jafar":package.Account("jafar@bro.bro","1234567")}

"""Functions related to system of the program"""
#
def execute_make_account(command,dictionary):
    parsed_argument = command.arg
    username = parsed_argument[0]
    email = parsed_argument[1]
    password = parsed_argument[2]
    dictionary.update({username:package.Account(email, password)})


def execute_view_account(command,dictionary):
    parsed_argument = command.arg
    if parsed_argument[0] == "accounts":
        print(list(dictionary.keys()))
    elif parsed_argument[1] == "email":
        print(dictionary.get(parsed_argument[0]).email)
    elif parsed_argument[1] == "password":
        print(dictionary.get(parsed_argument[0]).password)
    else:
        print("Such attribute doesn't exist.")

def execute_update_account(command,dictionary):
    parsed_argument = command.arg
    if parsed_argument[1] == "email":
        new_email = parsed_argument[2]
        dictionary[parsed_argument[0]].email = new_email
    elif parsed_argument[1] == "password":
        new_password = parsed_argument[2]
        dictionary[parsed_argument[0]].password = new_password
    else:
        print("Such attribute doesn't exist.")

def execute_delete_account(command,dictionary):
    parsed_argument = command.arg
    dictionary.pop(parsed_argument[0])




""""Main loop of the program/CLI"""
while True:
    try:
        user_command = input()
        parsed_user_command = package.Command.parse(user_command)
        if parsed_user_command.func == "mk":
            execute_make_account(parsed_user_command,saved_accounts)
            print("Account created successfully.")

        elif parsed_user_command.func == "vw":
            execute_view_account(parsed_user_command,saved_accounts)
        elif parsed_user_command.func == "updt":
            execute_update_account(parsed_user_command,saved_accounts)
            print(f"{parsed_user_command.arg[1].title()} updated successfully.")
        elif parsed_user_command.func == "dlt":
            username = parsed_user_command.arg[0]
            existence = package.Functions.check_username_validity(username,saved_accounts)
            if existence:
                execute_delete_account(parsed_user_command,saved_accounts)
                print("Account deleted successfully.")
            else:
                print("Account not found.")
    except IndexError:
        print("please ensure you entered a valid command. check the user manual.")




