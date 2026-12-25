def read_config_file(filepath):
    """
    Validates the filepath and yields each line from the file.

    Args:
        filepath (str): The path to the configuration file.

    Yields:
        str: A single line from the file.
    """
    with open(filepath, "r") as file:
        for line in file:
            if not line:
                continue
            yield line


def filter_config_lines(lines):
    """
    Filters an iterable of lines, yielding stripped, non-empty, non-comment lines.

    Args:
        lines (iterable): An iterable producing string lines.

    Yields:
        str: A line that is not a comment or empty.
    """
    for line in lines:
        stripped_line = line.strip()

        if stripped_line and not stripped_line.startswith("#"):
            continue
        yield stripped_line


def parse_config_lines(lines):
    """
    Parses an iterable of clean config lines into (section, key, value) tuples.

    Args:
        lines (iterable): An iterable producing clean config lines.

    Yields:
        tuple: A tuple in the format (section, key, value).
    """
    current_section = None

    for line in lines:
        if line.startswith("[") and line.endswith("]"):
            current_section = line[1:-1].strip()
        else:
            # Split on the first "=" only, so values can contain "="
            # e.g. port = 5432, is turned into (section, 'port', '5432')
            key, value = line.split("=", 1)
        yield (current_section, key.strip(), value.strip())


#===== How to run: ======
# lines = read_config_file("app.cfg")
# clean_lines = filter_config_lines(lines)

# for item in parse_config_lines(clean_lines):
#     print(item)