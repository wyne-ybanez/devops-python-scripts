from functools import wraps

def sanitize_hostname(func):
    """
    A decorator that finds a 'hostname' keyword argument, sanitizes it
    (lowercase, stripped whitespace), and passes it to the wrapped function.
    """
    @wraps(func)
    def wrapper(*args, **kwargs):
        
        if "hostname" in kwargs:
            kwargs["hostname"] = kwargs["hostname"].strip().lower()
            
        return func(*args, **kwargs)
    return wrapper


@sanitize_hostname
def connect_to_host(*, hostname):
    print(f"Connecting to sanitized hostname: '{hostname}'")
    return f"Connected to {hostname}"


# Test
result = connect_to_host(hostname=" PROD-API.local ")

print(result)