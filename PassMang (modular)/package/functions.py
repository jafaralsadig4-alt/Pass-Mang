class Functions:

    @staticmethod
    def check_username_validity(username,dictionary):
            return bool(dictionary.get(username))

