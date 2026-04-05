class Helpers:
    def check_list_of_type(lst, expected_type):
         return isinstance(lst, list) and all(isinstance(item, expected_type) for item in lst)