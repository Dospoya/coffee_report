import tabulate


def output_report(data: list[tuple[str, int]], headers: list[str]):
    print(
        tabulate.tabulate(
            data,
            headers=headers,
            tablefmt="grid",
            showindex=range(1, len(data) + 1),
        )
    )
