from bot.client import BinanceFuturesClient
from bot.logging_config import logger

def execute_trade(symbol: str, side: str, order_type: str, quantity: float, price: float = None, stop_price: float = None):
    """
    Works as the main controller: creates the client and runs the trade.
    Returns the order response if the trade succeeds, otherwise returns None.
    """
    logger.info(f"Initiating [cyan]{side}[/cyan] [yellow]{order_type}[/yellow] order for {quantity} {symbol}...")
    
    try:
        # Create an instance of our Binance Futures client
        client = BinanceFuturesClient()
        
        # Handle STOP_MARKET orders separately since they require stopPrice
        if order_type.upper() == "STOP_MARKET":
            if not stop_price:
                raise ValueError("stop_price must be provided for STOP_MARKET orders.")
            
            # STOP_MARKET orders require the stopPrice parameter
            # Here we directly call the underlying Binance client for this case
            params = {
                "symbol": symbol.upper(),
                "side": side.upper(),
                "type": "STOP_MARKET",
                "quantity": quantity,
                "stopPrice": stop_price
            }
            logger.debug(f"Sending bonus STOP_MARKET order: {params}")
            response = client.client.futures_create_order(**params)
        else:
            # For normal MARKET or LIMIT orders, use our wrapper function
            response = client.place_order(
                symbol=symbol,
                side=side,
                order_type=order_type,
                quantity=quantity,
                price=price
            )
        
        # Print a clear success message in the logs
        logger.info("[bold green]Order successfully executed![/bold green]")
        return response
        
    except ValueError as ve:
        # Handles validation errors like missing stop_price
        logger.error(f"[bold red]Validation Error:[/bold red] {ve}")
        return None
    except Exception as e:
        # The client already logs detailed API errors, so we just stop execution here
        logger.error("[bold red]Trade execution aborted due to errors.[/bold red]")
        return None