from .models import update_rush_level, get_rush_level


# STAFF rush update
def set_rush(level):

    update_rush_level(level)


# STUDENT / STAFF current rush fetch
def fetch_rush():

    rush = get_rush_level()

    if rush:
        return rush
    else:
        return "Low Rush"