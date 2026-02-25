from __future__ import annotations

from datetime import datetime
from functools import wraps
from typing import Any, Callable, Protocol, TypeVar


F = TypeVar("F", bound=Callable[..., Any])


def track_access(func: F) -> F:
    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        timestamp = datetime.now().isoformat(timespec="seconds")
        logged_args = args[1:] if args else args
        print(
            f"[{timestamp}] Called {func.__qualname__} "
            f"with args={logged_args}, kwargs={kwargs}"
        )
        return func(*args, **kwargs)

    return wrapper


def permission_check(required_role: str) -> Callable[[F], F]:
    def decorator(func: F) -> F:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            if not args:
                raise TypeError(
                    "Permission-protected call must receive at least one "
                    "positional argument (usually 'self')."
                )

            user = kwargs.get("user")
            if user is None:
                if len(args) < 2:
                    raise ValueError(
                        "User argument with a 'role' attribute is required."
                    )
                user = args[1]

            role = getattr(user, "role", None)
            if role != required_role:
                raise PermissionError(
                    f"User with role '{role}' is not allowed to call "
                    f"{func.__name__!r}. Required role: {required_role!r}."
                )

            return func(*args, **kwargs)

        return wrapper

    return decorator


class Titled(Protocol):
    title: str


def borrow_item(item: Titled) -> str:
    return f"You have borrowed '{item.title}'. Enjoy reading!"

