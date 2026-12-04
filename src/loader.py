import csv

def load_reference_string(filepath):
    pages = []
    with open(filepath, mode='r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            pages.append(int(row['page']))
    return pages