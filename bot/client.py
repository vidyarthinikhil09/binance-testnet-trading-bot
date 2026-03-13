import os
from dotenv import load_dotenv
from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceOrderException
from bot.logging_config import logger

# Load the environment variables stored inside the .env file
load_dotenv()

class BinanceFuturesClient:
    def __init__(self):
        """Sets up the Binance client and connects it to the Futures Testnet."""
        self.api_key = os.getenv("BINANCE_TESTNET_API_KEY")
        self.api_secret = os.getenv("BINANCE_TESTNET_API_SECRET")
        
        # Make sure API credentials exist before continuing
        if not self.api_key or not self.api_secret:
            logger.error("[bold red]API credentials missing.[/bold red] Please check your .env file.")
            raise ValueError("Missing Binance API credentials.")
            
        try:
            # Create the Binance client instance (testnet=True ensures we use the test environment)
            self.client = Client(self.api_key, self.api_secret, testnet=True)
            
            # Send a simple ping request to confirm the API connection works
            self.client.futures_ping()
            logger.debug("Successfully connected to Binance Futures Testnet.")
            
        except BinanceAPIException as e:
            logger.error(f"[bold red]Binance API Connection Error:[/bold red] {e.message}")
            raise
        except Exception as e:
            logger.error(f"[bold red]Failed to connect:[/bold red] {e}")
            raise

    def place_order(self, symbol: str, side: str, order_type: str, quantity: float, price: float = None):
        """
        Sends a trade order request to the Binance Futures Testnet (USDT-M).
        """
        try:
            # Prepare the basic order parameters required for any trade
            params = {
                "symbol": symbol.upper(),
                "side": side.upper(),
                "type": order_type.upper(),
                "quantity": quantity,
            }
            
            # LIMIT orders need an extra price value and timeInForce parameter
            if order_type.upper() == "LIMIT":
                if not price:
                    raise ValueError("Price must be specified for LIMIT orders.")
                params["price"] = price
                params["timeInForce"] = "GTC"  # Order stays active until manually cancelled
            
            logger.debug(f"Sending order request to Binance: {params}")
            
            # Call Binance Futures API to place the order
            response = self.client.futures_create_order(**params)
            
            # Log the response received from the Binance server
            logger.debug(f"Raw Order Response: {response}")
            
            return response
            
        except BinanceAPIException as e:
            # Handles API errors such as invalid symbols or balance issues
            logger.error(f"[bold red]Binance API Exception ({e.status_code}):[/bold red] {e.message}")
            raise
        except BinanceOrderException as e:
            # Handles cases where the order itself gets rejected
            logger.error(f"[bold red]Binance Order Exception ({e.status_code}):[/bold red] {e.message}")
            raise
        except Exception as e:
            # General fallback for unexpected errors like network failures
            logger.error(f"[bold red]Unexpected Order Error:[/bold red] {str(e)}")
            raise