from functools import wraps


def normalize_groups(groups):
    if groups is None:
        return []

    if not isinstance(groups, (list, tuple, set)):
        return [groups]

    return groups


def normalize_group_input(func):
    @wraps(func)
    def wrapper(user, groups, *args, **kwargs):
        return func(
            user,
            normalize_groups(groups),
            *args,
            **kwargs,
        )

    return wrapper
