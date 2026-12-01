from read_data import read_data
from find_all_users_id import find_all_users_id

def find_user_message_count(data: dict, users_id: list)->dict:
    """
    This function will find the user's message count.
    
    Parameters:
        data (dict): Dictionary containing the data of the json file
        user_id (list): User id of the user
    Returns:
        dict: Number of messages of the users
    """
    result = {}

    for i in users_id:
        if "user" not in i:
            continue
        count = 0
        for x in data["messages"]:
            if x.get("from_id") == i:
                if x.get("text"):
                    count += 1

        result[i] = count

    return result
        
data = read_data("data/result.json")
users_id=find_all_users_id(data)
print(find_user_message_count(data,users_id))




