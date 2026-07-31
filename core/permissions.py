from core.json_manager import JsonManager


json_manager = JsonManager(
    "assets/json"
)


def get_user_role(
    user_id
):

    data = json_manager.load_json(
        "admins.json"
    )


    admins = data.get(
        "admins",
        []
    )


    for admin in admins:

        if admin["id"] == user_id:

            return admin["role"]


    return None



def is_super_admin(
    user_id
):

    role = get_user_role(
        user_id
    )

    return role == "super_admin"