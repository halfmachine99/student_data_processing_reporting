"""Examples of Python collections used by the project."""

def count_frequency(items):
    counts = {}
    for item in items:
        counts[item] = counts.get(item, 0) + 1
    return counts


def unique_values(records, key):
    return {row[key] for row in records if key in row and row[key] is not None}


def collection_summary(records):
    subjects = ("maths", "science", "english")
    departments = unique_values(records, "department")
    cities = unique_values(records, "city")
    return subjects, departments, cities, count_frequency(row["department"] for row in records)


def sort_records(records, key, descending=False):
    return sorted(records, key=lambda row: row.get(key, 0), reverse=descending)
