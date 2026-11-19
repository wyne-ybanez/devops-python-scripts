def parse_log_line(log_line: str) -> dict | None:
    """
    Parses a single log line into a structured dictionary.

    The expected log format is: "TIMESTAMP [LOG_LEVEL] MESSAGE"
    Example: "2024-05-20T13:45:10Z [INFO] User 'alice' logged in successfully."

    Args:
        log_line: A string representing a single line from a log file.

    Returns:
        A dictionary containing the 'timestamp', 'log_level', and 'message'
        if the log line is valid, otherwise None.
    """
    #
    # {
    # 'timestamp': '2024-05-20T14:00:05Z',
    # 'log_level': 'ERROR',
    # 'message': 'Failed to connect to database.'
    # }
    
    log_dict = {}
    headings = ["timestamp", "log_level", "message"]

    # 1. Check if the log_line is valid. If not, return None.
    if not isinstance(log_line, str):
        return None
    print(log_line)

    # 2. Split the line into its constituent parts: timestamp, log_level, and message.
    message_parts = log_line.strip().split(maxsplit=2) # List
    if len(message_parts) < 3:
        return None
    print(message_parts)

    # 3. Clean up the log_level to remove the square brackets.
    log_level = message_parts[1]
    has_brackets = log_level.startswith("[") and log_level.endswith("]")
    has_curly = log_level.startswith("{") and log_level.endswith("}")
    if not (has_brackets or has_curly):
        return None
    log_level_cleaned = log_level.strip("[](){}")
    print(log_level_cleaned)

    # 4. Prepare log data
    log_data = [message_parts[0], log_level_cleaned, message_parts[2]]
    print(log_data)

    # 5. Create and return a dictionary with the extracted parts.
    data_template = zip(headings, log_data) # match headings with data
    log_dict = dict(data_template) # turn into readable dictionary
    return log_dict

parse_log_line("2024-05-20T14:00:05Z {ERROR} Failed to connect to database.")