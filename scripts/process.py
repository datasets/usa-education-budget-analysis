#!/usr/bin/python

import os
import re
import csv
import zipfile
import requests
import openpyxl
import pandas as pd

from bs4 import BeautifulSoup

zip_file_path = "archive/hist_budget.zip"
HEADERS = {"User-Agent": "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"}


def retrieve_zip():
    """
    Downloades zip data to archive directory
    """
    origin = "https://www.whitehouse.gov/omb/budget/historical-tables/"
    response = requests.get(origin, headers=HEADERS, timeout=60)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    zip_url = None
    for link in soup.find_all("a", href=True):
        href = link.get("href")
        if not isinstance(href, str):
            continue
        # e.g. .../wp-content/uploads/2026/04/hist_fy2027.zip
        if href.lower().endswith(".zip") and "hist" in href.lower().rsplit("/", 1)[-1]:
            zip_url = href
            break

    if not zip_url:
        raise RuntimeError("Unable to locate historical budget ZIP URL on source page")

    if zip_url.startswith("/"):
        zip_url = f"https://www.whitehouse.gov{zip_url}"

    download = requests.get(zip_url, headers=HEADERS, timeout=120)
    download.raise_for_status()
    with open(zip_file_path, "wb") as f:
        f.write(download.content)

    with zipfile.ZipFile(zip_file_path, "r") as zip_ref:
        # Iterate through the files in the zip
        for file in zip_ref.namelist():
            # Check if the file is 'hist05z2.xlsx' or 'hist05z4.xlsx'
            if re.search(r"hist05z2(_fy\d+)?\.xlsx$", file):
                # Extract and rename to 'budget.xlsx'
                zip_ref.extract(file, "archive")
                os.rename(
                    os.path.join("archive", file),
                    os.path.join("archive", "budget.xlsx"),
                )
                print(f"Extracted and renamed: {file} to budget.xlsx")

            elif re.search(r"hist05z4(_fy\d+)?\.xlsx$", file):
                # Extract and rename to 'discretionary-budget.xlsx'
                zip_ref.extract(file, "archive")
                os.rename(
                    os.path.join("archive", file),
                    os.path.join("archive", "discretionary-budget.xlsx"),
                )
                print(f"Extracted and renamed: {file} to discretionary-budget.xlsx")

    # Remove the ZIP file after extraction and renaming
    os.remove(zip_file_path)


def update_gdp():
    source = (
        "https://raw.githubusercontent.com/datasets/gdp/refs/heads/main/data/gdp.csv"
    )
    response = requests.get(source, headers=HEADERS, timeout=60)
    response.raise_for_status()
    with open("archive/gdp.csv", "w") as f:
        f.write(response.text)


def csv_from_excel():
    """
    Converts excel file to csv
    """
    wb = openpyxl.load_workbook("archive/budget.xlsx")
    sh = wb.active  # Get the first sheet

    # Open the CSV file to write
    with open("archive/budget.csv", "w", newline="") as budget:
        wr = csv.writer(budget, quoting=csv.QUOTE_ALL)

        # Loop through rows starting from the third row (index 2)
        for row in sh.iter_rows(min_row=3, values_only=True):
            # Write each row to the CSV file
            wr.writerow(row)


def process_budget():
    # un-pivot the table
    fo = open("archive/budget.csv")
    lines = [row for row in csv.reader(fo)]
    headings = lines[0]
    lines = lines[1:]

    outheadings = ["Name", "Year", "Value"]
    outlines = []

    for row in lines:
        for idx, year in enumerate(headings[1:]):
            if row[idx + 1]:
                value = row[idx + 1]
                if year != "TQ":
                    if "estimate" not in year and ".........." not in value:
                        outlines.append(row[:1] + [int(year), value])
                    else:
                        year = year.replace(" estimate", "")
                        value = value.replace("..........", "")
                        outlines.append(row[:1] + [int(year), value])
    writer = csv.writer(open("data/budget.csv", "w"))
    writer.writerow(outheadings)
    writer.writerows(outlines)


def process_budget_education():
    # un-pivot the table
    fo = open("archive/budget.csv")
    lines = [row for row in csv.reader(fo)]
    headings = lines[0]
    lines = lines[1:]

    outheadings = ["Year", "Value"]
    outlines = []

    for row in lines:
        for idx, year in enumerate(headings[1:]):
            if row[idx + 1]:
                value = row[idx + 1]
                if row[0] == "Department of Education" and year != "TQ":
                    outlines.append([str(year), value])
    writer = csv.writer(open("data/budget-education.csv", "w"))
    writer.writerow(outheadings)
    writer.writerows(outlines)


def calculate_data():
    with (
        open("data/budget-education.csv", "r") as inp1,
        open("archive/gdp.csv", "r") as inp2,
        open("data/data.csv", "w") as out,
    ):
        writer = csv.writer(out)
        reader1 = csv.reader(inp1)
        reader2 = csv.reader(inp2)
        next(reader1, None)  # skip the headers
        reader1_list = list(reader1)
        reader2_list = list(reader2)
        writer.writerow(("YEAR", "BUDGET_ON_EDUCATION", "GDP", "RATIO"))
        for row in reader1_list:
            for row1 in reader2_list:
                if row[0] == row1[2] and row1[1] == "USA":
                    row.append(round((float(row1[3]) / 1000000), 2))
                    row.append(round((float(row[1]) / float(row[2])), 5) * 100)
                    writer.writerow(row)


def process():
    print("Processing data...")

    print("Updating GDP data...")
    update_gdp()
    print("Extracting data...")
    retrieve_zip()
    print("Converting excel to csv...")
    csv_from_excel()
    print("Processing budget data...")
    process_budget()
    print("Processing budget education data...")
    process_budget_education()
    print("Processing final data...")
    calculate_data()
    print("Done!")


if __name__ == "__main__":
    process()
