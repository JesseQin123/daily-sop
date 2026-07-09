#!/usr/bin/env python3
"""
Daily SOP System for Jesse Qin
Helps manage mood-driven productivity with structured daily plans
"""

import json
import os
import sys
from datetime import datetime, timedelta
from pathlib import Path

import click
import yaml
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.layout import Layout
from rich.text import Text

# Setup
BASE_DIR = Path(__file__).parent
CONFIG_FILE = BASE_DIR / "priorities.yaml"
LOG_DIR = BASE_DIR / "logs"
LOG_DIR.mkdir(exist_ok=True)
COMPLETION_LOG = LOG_DIR / "completion.json"

console = Console()


def load_config():
    """Load priorities.yaml configuration"""
    if not CONFIG_FILE.exists():
        console.print("[red]Error: priorities.yaml not found[/red]")
        sys.exit(1)

    with open(CONFIG_FILE, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def load_completion_log():
    """Load completion log from JSON"""
    if not COMPLETION_LOG.exists():
        return {}

    with open(COMPLETION_LOG, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return {}


def save_completion_log(data):
    """Save completion log to JSON"""
    with open(COMPLETION_LOG, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def get_today_key():
    """Get today's date key (YYYY-MM-DD)"""
    return datetime.now().strftime("%Y-%m-%d")


def get_weekday_name():
    """Get today's weekday name in lowercase"""
    weekdays = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]
    return weekdays[datetime.now().weekday()]


def get_today_schedule(config):
    """Get today's schedule from weekly_schedule"""
    weekday = get_weekday_name()
    schedule = config.get("weekly_schedule", {}).get(weekday, {})
    return schedule


def calculate_streak():
    """Calculate current consistency streak"""
    log = load_completion_log()
    today = datetime.now()
    streak = 0

    # Check backwards from today
    for i in range(100):  # Max 100 days back
        check_date = (today - timedelta(days=i)).strftime("%Y-%m-%d")
        day_data = log.get(check_date, {})

        # Check if any task was completed
        tasks = day_data.get("tasks", {})
        if any(tasks.values()):
            streak += 1
        else:
            if i > 0:  # Don't break on today if nothing yet
                break

    return streak


def get_today_tasks(config):
    """Build today's task list based on schedule"""
    schedule = get_today_schedule(config)
    theme = schedule.get("theme", "灵活安排")
    blocks = schedule.get("blocks", [])

    # Map focus areas to more specific tasks
    tasks = []
    for block in blocks:
        focus = block.get("focus", "")
        time_alloc = block.get("time", "")

        task = {
            "focus": focus,
            "time": time_alloc,
            "completed": False
        }
        tasks.append(task)

    return {
        "theme": theme,
        "tasks": tasks
    }


@click.group()
def cli():
    """Daily SOP System - Stay consistent, build momentum"""
    pass


@cli.command()
def plan():
    """Show today's plan with time blocks"""
    config = load_config()
    log = load_completion_log()
    today_key = get_today_key()
    weekday = get_weekday_name()

    # Get today's schedule
    today_data = get_today_tasks(config)
    theme = today_data["theme"]
    tasks = today_data["tasks"]

    # Load completion status
    today_log = log.get(today_key, {"tasks": {}, "completed_at": None})
    completed_tasks = today_log.get("tasks", {})

    # Create layout
    layout = Layout()

    # Header
    header = Panel(
        f"📅 {weekday.upper()} - {theme}",
        style="bold blue",
        expand=False
    )

    # Tasks table
    table = Table(title="Today's Focus Blocks", show_header=True, header_style="bold")
    table.add_column("Task", style="cyan")
    table.add_column("Time", style="magenta")
    table.add_column("Status", style="green")

    for i, task in enumerate(tasks):
        focus = task["focus"]
        time_alloc = task["time"]
        task_key = f"task_{i}"
        is_done = completed_tasks.get(task_key, False)
        status = "✅ Done" if is_done else "⏳ To Do"
        status_style = "green" if is_done else "yellow"

        table.add_row(focus, time_alloc, Text(status, style=status_style))

    # Summary
    total_time = sum([parse_time(t["time"]) for t in tasks])
    completed_count = sum([1 for t in tasks if completed_tasks.get(f"task_{i}", False)])

    summary = Panel(
        f"Total Time: {total_time}h | Completed: {completed_count}/{len(tasks)}",
        style="bold"
    )

    # Streak
    streak = calculate_streak()
    streak_panel = Panel(
        f"🔥 Consistency Streak: {streak} days",
        style="bold green" if streak > 0 else "dim"
    )

    # Print
    console.print(header)
    console.print(table)
    console.print(summary)
    console.print(streak_panel)

    # Also show linear issues for today
    console.print("\n[bold blue]📋 Remember:[/bold blue]")
    console.print("  • Complete at least 1 Linear issue today")
    console.print("  • One thing at a time")
    console.print("  • Use 'done' command to mark tasks as complete")


@cli.command()
@click.argument("task_index", type=int, required=False)
@click.option("--task", "-t", help="Task name or partial match")
def done(task_index, task):
    """Mark task as complete"""
    config = load_config()
    log = load_completion_log()
    today_key = get_today_key()

    # Get today's schedule
    today_data = get_today_tasks(config)
    tasks = today_data["tasks"]

    # Initialize today's log if needed
    if today_key not in log:
        log[today_key] = {"tasks": {}, "completed_at": datetime.now().isoformat()}

    completed_tasks = log[today_key]["tasks"]

    if task_index is not None:
        # Mark by index
        task_key = f"task_{task_index}"
        if task_index >= len(tasks):
            console.print(f"[red]Error: Task {task_index} not found[/red]")
            return

        focus = tasks[task_index]["focus"]
        completed_tasks[task_key] = True
        console.print(f"✅ Marked as done: {focus}")

    elif task:
        # Mark by task name match
        found = False
        for i, t in enumerate(tasks):
            if task.lower() in t["focus"].lower():
                task_key = f"task_{i}"
                completed_tasks[task_key] = True
                console.print(f"✅ Marked as done: {t['focus']}")
                found = True
                break

        if not found:
            console.print(f"[red]No task matching '{task}' found[/red]")
            return
    else:
        console.print("[red]Please provide either task index or --task name[/red]")
        return

    # Update log
    log[today_key]["updated_at"] = datetime.now().isoformat()
    save_completion_log(log)

    # Show new progress
    completed_count = sum(completed_tasks.values())
    console.print(f"[green]Progress: {completed_count}/{len(tasks)} tasks done[/green]")


@cli.command()
def review():
    """Show weekly summary"""
    log = load_completion_log()
    config = load_config()

    # Calculate this week (last 7 days)
    today = datetime.now()
    week_data = {}

    for i in range(7):
        date = (today - timedelta(days=i)).strftime("%Y-%m-%d")
        if date in log:
            day_log = log[date]
            tasks = day_log.get("tasks", {})
            completed = sum(tasks.values())
            total = len(tasks)
            week_data[date] = {
                "completed": completed,
                "total": total,
                "done": completed > 0
            }

    # Create table
    table = Table(title="Weekly Summary (Last 7 Days)", show_header=True, header_style="bold")
    table.add_column("Date", style="cyan")
    table.add_column("Tasks", style="magenta")
    table.add_column("Status", style="green")

    total_days_active = 0
    total_tasks_completed = 0

    for i in range(6, -1, -1):
        date = (today - timedelta(days=i)).strftime("%Y-%m-%d")
        weekday = (today - timedelta(days=i)).strftime("%a")

        if date in week_data:
            data = week_data[date]
            status = f"✅ {data['completed']}/{data['total']}"
            status_style = "green"
            total_days_active += 1
            total_tasks_completed += data["completed"]
        else:
            status = "⊘ Rest"
            status_style = "dim"

        table.add_row(f"{weekday} {date}", "", Text(status, style=status_style))

    # Summary
    summary = f"""
[bold]This Week Summary:[/bold]
  • Active Days: {total_days_active}/7
  • Tasks Completed: {total_tasks_completed}
  • Consistency: {int(total_days_active/7*100)}%

[yellow]Next Review Date: Friday[/yellow]
Use 'weekly_review_template.md' to document your progress
    """

    console.print(table)
    console.print(Panel(summary, style="bold blue"))


@cli.command()
def streak():
    """Show current consistency streak"""
    streak_count = calculate_streak()
    log = load_completion_log()

    # Find the last active day
    today = datetime.now()
    last_active = None

    for i in range(100):
        date = (today - timedelta(days=i)).strftime("%Y-%m-%d")
        if date in log:
            day_log = log[date]
            tasks = day_log.get("tasks", {})
            if any(tasks.values()):
                last_active = date
                break

    # Display
    if streak_count > 0:
        fire_emoji = "🔥" * min(streak_count, 5)
        panel = Panel(
            f"{fire_emoji}\n\n[bold green]Streak: {streak_count} days[/bold green]\n\n"
            f"Last active: {last_active or 'N/A'}",
            style="bold green",
            title="Consistency Tracker"
        )
    else:
        panel = Panel(
            "[yellow]No streak yet[/yellow]\n\nStart today with 'daily_sop plan' and 'daily_sop done'",
            style="bold yellow",
            title="Consistency Tracker"
        )

    console.print(panel)


@cli.command()
@click.option("--clear", is_flag=True, help="Clear all logs (DANGER)")
def init(clear):
    """Initialize or reset the SOP system"""
    if clear:
        if click.confirm("⚠️  Clear all logs? This cannot be undone."):
            COMPLETION_LOG.unlink(missing_ok=True)
            console.print("[green]✅ Logs cleared[/green]")
    else:
        # Just verify files exist
        if CONFIG_FILE.exists():
            console.print("[green]✅ Config loaded[/green]")
        else:
            console.print("[red]❌ Config not found[/red]")

        console.print("\n[bold]Next steps:[/bold]")
        console.print("1. Review priorities.yaml")
        console.print("2. Run: daily_sop plan")
        console.print("3. Complete tasks: daily_sop done 0")
        console.print("4. Weekly review: daily_sop review")


def parse_time(time_str):
    """Convert time string like '2h' or '1.5h' to float"""
    if isinstance(time_str, (int, float)):
        return float(time_str)

    time_str = str(time_str).lower().strip()
    if "h" in time_str:
        return float(time_str.replace("h", ""))
    return 0.0


if __name__ == "__main__":
    cli()
