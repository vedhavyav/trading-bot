import click
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text
from bot.orders import place_binance_order
import logging

# We suppress the root logger outputs to console if any, 
# so click and rich handle all terminal UX.
logging.getLogger("trading_bot").propagate = False

console = Console()

@click.group()
def cli():
    """Binance Futures Testnet Trading Bot CLI."""
    pass

@cli.command()
@click.option('--symbol', required=True, prompt=True, help='Trading pair symbol (e.g., BTCUSDT)')
@click.option('--side', required=True, prompt=True, type=click.Choice(['BUY', 'SELL'], case_sensitive=False), help='Order side: BUY or SELL')
@click.option('--type', 'order_type', required=True, prompt=True, type=click.Choice(['MARKET', 'LIMIT'], case_sensitive=False), help='Order type: MARKET or LIMIT')
@click.option('--quantity', required=True, prompt=True, type=float, help='Quantity to trade')
@click.option('--price', type=float, help='Price (required for LIMIT orders)')
def order(symbol: str, side: str, order_type: str, quantity: float, price: float):
    """Place a new order on Binance Futures Testnet."""
    
    # Pre-validation for price if LIMIT
    if order_type.upper() == 'LIMIT' and price is None:
        price = click.prompt("Price for LIMIT order", type=float)

    console.print(Panel(Text("Submitting Order...", justify="center", style="bold blue")))

    summary_table = Table(title="Order Request Summary")
    summary_table.add_column("Parameter", style="cyan", no_wrap=True)
    summary_table.add_column("Value", style="magenta")
    summary_table.add_row("Symbol", symbol.upper())
    summary_table.add_row("Side", side.upper())
    summary_table.add_row("Type", order_type.upper())
    summary_table.add_row("Quantity", str(quantity))
    if order_type.upper() == "LIMIT":
        summary_table.add_row("Price", str(price))

    console.print(summary_table)

    try:
        response = place_binance_order(symbol, side, order_type, quantity, price)
        
        console.print("\n[bold green][SUCCESS] Order Successfully Placed![/bold green]")
        
        response_table = Table(title="Order Response Details")
        response_table.add_column("Field", style="cyan")
        response_table.add_column("Value", style="green")
        
        keys_to_display = ['orderId', 'symbol', 'status', 'clientOrderId', 'executedQty', 'avgPrice', 'type', 'side']
        for key in keys_to_display:
            if key in response:
                response_table.add_row(key, str(response[key]))
                
        console.print(response_table)

    except Exception as e:
        console.print(f"\n[bold red][ERROR] Failed to place order:[/bold red] {str(e)}")

if __name__ == '__main__':
    cli()
