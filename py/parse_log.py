LOG = "tmp/log.out"
MAX_LEN = 25

# def find_variables(data: list[tuple[str, str]]) -> list[str]:
#     # not efficent, but whatever
#     variables: list[str] = []
#     for name, _ in data:
#         if name not in variables:
#             variables.append(name)
    
#     return variables

def print_formatted_table(table: list[list[str | None]], headings: list[str]) -> None:
    table_data: list[list[str]] = [["" for _ in range(max(map(len, table)))] for _ in range(len(table) + 1)]
    column_sizes: list[int] = [min(len(heading), MAX_LEN) for heading in headings]

    for row in table:
        for col, value in enumerate(row):
            if value:
                column_sizes[col] = min(max(column_sizes[col], len(value)), MAX_LEN)
    
    for col, heading in enumerate(headings):
        table_data[0][col] = heading.rjust(column_sizes[col])

    for row_index, row in enumerate(table, 1):
        for col, size in enumerate(column_sizes):
            table_data[row_index][col] = " " * size
            if col >= len(row):
                continue

            val = row[col]
            if not val:
                continue

            table_data[row_index][col] = val.rjust(size)[:MAX_LEN]
    
    empty_row = "+" + "+".join("-" * (size + 2) for size in column_sizes) + "+"

    print(empty_row)
    for table_row in table_data:
        print("| " + " | ".join(table_row) + " |")
        print(empty_row)

def print_table_html(table: list[list[str | None]], headings: list[str]) -> None:
    rows: list[str] = []
    rows.append("".join(f"<th>{item}</th>" for item in headings))
    for row in table:
        rows.append("".join(f"<td>{item[:MAX_LEN] if item else ''}</td>" for item in row) + "<td></td>" * (len(headings) - len(row)))

    print(f"<table class='table table-bordered text-center'>")
    print(f"<thead><tr>{rows[0]}</tr></thead>")
    print(f"<tbody>")
    for row_html in rows[1:]:
        print(f"<tr>{row_html}</tr>")
    print(f"</tbody>")
    print(f"</table>")

def main() -> None:
    with open(LOG) as file:
        lines = file.read().splitlines()
    
    table: list[list[str | None]] = [[]]
    variables: list[str] = [] # fix later
    prev_index = -1

    for action, data in (line.split(": ", maxsplit=2) for line in lines):
        match action:
            case "variable assigned":
                name, value = data.split(" = ", maxsplit=2)
                if name not in variables:
                    table[-1].append(value)
                    variables.append(name)
                elif prev_index < variables.index(name):
                    table[-1][variables.index(name)] = value
                else:
                    table.append([None for _ in variables])
                    table[-1][variables.index(name)] = value

                prev_index = variables.index(name)
            case "function call": ...
            case "function return": ...
            case _: raise ValueError(f"Unknown action: {action}")
    
    print_table_html(table, variables)
    # print_formatted_table(table, variables)

if __name__ == "__main__":
    main()