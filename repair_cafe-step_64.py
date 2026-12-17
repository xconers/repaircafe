# === Stage 64: Проверка типов ===
# Project: RepairCafe
import functools


def type_check(*expected_types):
    """Runtime type-checking decorator for public functions.

    Ensures that positional arguments match one of the provided types,
    and returns the original value unchanged on success.
    """

    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for value in list(args) + list(kwargs.values()):
                if not isinstance(value, expected_types):
                    raise TypeError(
                        f"{func.__name__}(): expected one of "
                        f"{expected_types}, got {type(value).__name__} "
                        f"(value={value!r})"
                    )
            return func(*args, **kwargs)

        return wrapper

    return decorator


@type_check(str, int, float)
def estimate_price(device, hours, parts_cost=0):
    return hours * 50 + parts_cost


@type_check(str, bool)
def is_device_under_warranty(device, active):
    return active


@type_check(list, int)
def count_available_parts(parts, quantity):
    return sum(1 for _ in parts if quantity > 0)


if __name__ == "__main__":
    print(estimate_price("Laptop", 3, 1200))
    print(is_device_under_warranty("Phone", True))
    print(count_available_parts(["A", "B", "C"], 2))
