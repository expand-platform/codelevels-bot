from dataclasses import dataclass

@dataclass
class FormatVariables:
    """ list of variables that can be used in messages, such as {first_name}, {username}, etc. """
    user_id: str = "id"
    username: str = "username"
    first_name: str = "first_name"
    access_level: str = "access_level"
    

FORMAT_VARIABLES = FormatVariables()


