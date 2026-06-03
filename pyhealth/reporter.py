from rich.console import Console
from rich.table import Table


def display_results(results):
    console = Console()

    table = Table(title="PyHealth Report", show_lines=True)

    table.add_column("Package", style="cyan")
    table.add_column("Current Version", style="yellow")
    table.add_column("Latest Version", style="green")
    table.add_column("Status", style="magenta")
    table.add_column("Vulnerabilities", style="red")
    table.add_column("Stars", style="blue")
    table.add_column("Activity", style="green")
    table.add_column("Health", style="bright_green")

    for package in results:
        table.add_row(
            package["name"],
            package["current_version"],
            package["latest_version"],
            package["status"],
            str(package["vulnerability_count"]),
            str(package["stars"]),
            package["activity"],
            str(package["health_score"])
        )

    console.print(table)

    if not results:
        console.print()
        console.print("[bold yellow]No packages scanned.[/bold yellow]")
        return

    project_score = round(
        sum(
            package["health_score"]
            for package in results
        ) / len(results)
    )

    console.print()
    console.print(
        f"[bold cyan]Project PyHealth Score:[/bold cyan] {project_score}/100"
    )