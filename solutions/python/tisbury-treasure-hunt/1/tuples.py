"""Functions to help Azara and Rui locate pirate treasure."""


def get_coordinate(record):
    """Return coordinate value from a tuple containing the treasure name and coordinate."""
    return record[1]


def convert_coordinate(coordinate):
    """Convert a coordinate string into a tuple."""
    return tuple(coordinate)


def compare_records(azara_record, rui_record):
    """Determine whether the coordinates match."""
    return convert_coordinate(azara_record[1]) in rui_record


def create_record(azara_record, rui_record):
    """Create a combined record if the coordinates match."""
    if compare_records(azara_record, rui_record):
        return azara_record + rui_record

    return "not a match"


def clean_up(combined_record_group):
    """Create a multi-line string containing cleaned records."""
    report = ""

    for item in combined_record_group:
        report += f"{(item[0], item[2], item[3], item[4])}\n"

    return report