import typer
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from bot.validators import validate_symbol, validate_side, validate_order_type, validate_quantity
from bot.orders import execute_trade
from bot.logging_config import logger

# Initialize the Typer CLI app and the Rich console for formatted output
app = typer.Typer(help="Binance Futures Testnet Trading Bot")
console = Console()

@app.command()
def place_order(
    symbol: str = typer.Option(..., "--symbol", "-s", help="Trading pair, e.g., BTCUSDT"),
    side: str = typer.Option(..., "--side", "-S", help="BUY or SELL"),
    order_type: str = typer.Option("MARKET", "--type", "-t", help="MARKET, LIMIT, or STOP_MARKET"),
    quantity: float = typer.Option(..., "--qty", "-q", help="Amount to trade"),
    price: float = typer.Option(None, "--price", "-p", help="Price (Required for LIMIT orders)"),
    stop_price: float = typer.Option(None, "--stop", "-sp", help="Stop Price (Required for STOP_MARKET)")
):
    """
    Allows the user to place a trade order on the Binance Futures Testnet.
    """
    # Display a simple banner so the user knows the bot has started
    console.print(Panel.fit("[bold blue]Binance Futures Trading Bot[/bold blue]", border_style="blue"))
    
    try:
        # Step 1: Validate the inputs before sending anything to the API
        with console.status("[bold green]Validating inputs...[/bold green]"):
            clean_symbol = validate_symbol(symbol)
            clean_side = validate_side(side)
            clean_order_type = validate_order_type(order_type)
            clean_qty = validate_quantity(quantity)
            
            # Extra checks for order types that require additional parameters
            if clean_order_type == "LIMIT" and price is None:
                console.print("[bold red]Error:[/bold red] LIMIT orders require a --price.")
                raise typer.Exit(code=1)
                
            if clean_order_type == "STOP_MARKET" and stop_price is None:
                console.print("[bold red]Error:[/bold red] STOP_MARKET orders require a --stop price.")
                raise typer.Exit(code=1)

        # Step 2: Send the trade request to the execution layer
        with console.status(f"[bold yellow]Executing {clean_side} {clean_order_type} order for {clean_qty} {clean_symbol}...[/bold yellow]"):
            response = execute_trade(
                symbol=clean_symbol,
                side=clean_side,
                order_type=clean_order_type,
                quantity=clean_qty,
                price=price,
                stop_price=stop_price
            )

        # Step 3: Show the result of the trade to the user
        if response:
            # Build a clean table showing the important order details
            table = Table(title="Order Confirmation", show_header=True, header_style="bold magenta")
            table.add_column("Key", style="dim", width=15)
            table.add_column("Value", justify="left")

            table.add_row("Order ID", str(response.get("orderId", "N/A")))
            table.add_row("Symbol", response.get("symbol", clean_symbol))
            table.add_row("Side", response.get("side", clean_side))
            table.add_row("Type", response.get("type", clean_order_type))
            table.add_row("Status", f"[bold green]{response.get('status', 'NEW')}[/bold green]")
            table.add_row("Executed Qty", str(response.get("executedQty", "0")))
            table.add_row("Avg Price", str(response.get("avgPrice", "0.0")))

            # Print the order summary table
            console.print(table)
            logger.info("Order confirmation displayed to user.")
        else:
            console.print("[bold red]Order failed to execute. Please check the logs for detailed errors.[/bold red]")

    except ValueError as e:
        console.print(f"[bold red]Input Error:[/bold red] {e}")
    except Exception as e:
        console.print(f"[bold red]Unexpected Application Error:[/bold red] {e}")

if __name__ == "__main__":
    app()