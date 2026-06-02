import click
from pydantic import ValidationError
from investment_ai.db.init_db import init_db
from investment_ai.data.user_profile_loader import load_user_profile
from investment_ai.data.portfolio_loader import load_portfolio_snapshot
from investment_ai.agents.manager import ManagerAgent


@click.group()
def cli() -> None:
    pass


@cli.command("init-db")
def cmd_init_db() -> None:
    """Create the SQLite database and tables."""
    init_db()
    click.echo("Database initialized successfully.")


@cli.command("validate-inputs")
def cmd_validate_inputs() -> None:
    """Load and validate user_profile.json and portfolio_snapshot.json."""
    errors: list[str] = []

    try:
        profile = load_user_profile()
        click.echo(
            f"user_profile.json OK — risk_tolerance={profile.risk_tolerance}, "
            f"monthly_budget=${profile.monthly_budget_usd:,.0f}"
        )
    except FileNotFoundError as e:
        errors.append(f"user_profile.json not found: {e}")
    except ValidationError as e:
        errors.append(f"user_profile.json validation failed:\n{e}")

    try:
        snapshot = load_portfolio_snapshot()
        click.echo(
            f"portfolio_snapshot.json OK — {len(snapshot.positions)} positions, "
            f"cash=${snapshot.cash_usd:,.0f}"
        )
    except FileNotFoundError as e:
        errors.append(f"portfolio_snapshot.json not found: {e}")
    except ValidationError as e:
        errors.append(f"portfolio_snapshot.json validation failed:\n{e}")

    if errors:
        for err in errors:
            click.echo(f"ERROR: {err}", err=True)
        raise SystemExit(1)


@cli.command("mock-report")
def cmd_mock_report() -> None:
    """Generate a mock daily Markdown report."""
    agent = ManagerAgent()
    path = agent.run_mock_daily_report()
    click.echo(f"Mock report written to: {path}")


if __name__ == "__main__":
    cli()
