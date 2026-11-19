inventory = [
    {'name': 'web-01', 'region': 'us-east-1', 'status': 'active'},
    {'name': 'db-01', 'region': 'eu-west-1', 'status': 'active'},
    {'name': 'app-01', 'region': 'us-east-1', 'status': 'inactive'},
    {'name': 'web-02', 'region': 'us-east-1', 'status': 'active'},
    {'name': 'monitor-01', 'region': 'eu-west-1', 'status': 'down'} # Invalid status
]


def validate_server(server: dict) -> bool:
    """
    Validates a single server dictionary based on a set of rules.

    Rules:
    - Must be a dictionary.
    - Must contain 'name', 'region', and 'status' keys.
    - 'name' and 'region' must be non-empty strings.
    - 'status' must be either 'active' or 'inactive'.

    Args:
        server: A dictionary representing a server.

    Returns:
        True if the server is valid, False otherwise.
    """
    
    # input server:
    # [
    #     {'name': 'web-01', 'region': 'us-east-1', 'status': 'active'},
    #     {'name': 'db-01', 'region': 'eu-west-1', 'status': 'active'},
    #     {'name': 'app-01', 'region': 'us-east-1', 'status': 'inactive'},
    #     {'name': 'web-02', 'region': 'us-east-1', 'status': 'active'},
    #     {'name': 'monitor-01', 'region': 'eu-west-1', 'status': 'down'} # Invalid status
    # ]
    
    # 1. Check if the input is a dictionary.
    if not isinstance(server, dict):
        return False

    # 2. Check for the presence of all required keys.
    required_keys = {"name", "region", "status"}
    if not required_keys.issubset(server.keys()):
        return False

    # 3. Check the data types and values for 'name', 'region', and 'status'.
    name = server["name"]
    region = server["region"]
    status = server["status"]

    # 4. Return False at the first sign of invalid data.
    if not isinstance(name, str) or not name:
        return False
    if not isinstance(region, str) or not region:
        return False
    if status not in ("active", "inactive"):
        return False # invalid status

    # if (is_server):
    #     print("value:", is_server, "(this is a valid server)")
    
    # print(server)
    return True


def generate_inventory_report(servers: list[dict]) -> dict:
    """
    Processes a list of server dictionaries to generate a structured inventory report,
    ignoring any invalid server entries.

    Args:
        servers: A list of dictionaries, where each dictionary represents a server.

    Returns:
        A dictionary where keys are regions, containing 'active' and 'inactive' lists.
    """

    # 1. Handle non-list inputs gracefully.
    if not isinstance(servers, list):
        return {}

    report = {}

    # 2. Loop through the 'servers' list. For each server...
    # 3. ...call validate_server(). If it's invalid, skip to the next server.
    for server in servers: 
        if not validate_server(server):
            continue

        region = server["region"]
        status = server["status"] 
        name = server["name"]
        
        if region not in report:
            report[region] = {"active": [], "inactive": []}

        # 4. If it's valid, extract its data and add it to the report, creating new region entries as needed.
        report[region][status].append(name)

    print(report)
    return report


generate_inventory_report(inventory)


