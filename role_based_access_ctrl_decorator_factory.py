from functools import wraps

def require_role(required_role):
    """
    A decorator factory that creates a decorator to check for a specific user role.

    Args:
        required_role (str): The role string that the user must have.

    Returns:
        A decorator function.
    """
    def decorator(func):
        
        @wraps(func)
        def wrapper(*args, **kwargs):
            user = kwargs["user"]

            if required_role not in user["roles"]:
                raise PermissionError
            return func(*args, **kwargs)
        return wrapper
        
    return decorator

# Example Usage
# @require_role("admin")
# def delete_server(server_id, user):
#     """Deletes a server."""
#     return f"Server {server_id} deleted successfully."


# admin_user = {
#     "name": "alice",
#     "roles": ["admin", "viewer"]
# }

# viewer_user = {
#     "name": "bob",
#     "roles": ["viewer"]
# }

# # Allowed
# print(delete_server(101, user=admin_user))

# # Denied
# print(delete_server(101, user=viewer_user))