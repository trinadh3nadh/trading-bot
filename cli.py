import typer
from bot.client import BinanceClient
from bot.orders import place_order
from bot.validators import validate_side, validate_order_type, validate_quantity
from bot.logging_config import logger

app = typer.Typer()


@app.command()
def trade(
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: float = None
):
    try:
        side = validate_side(side)
        order_type = validate_order_type(order_type)
        quantity = validate_quantity(quantity)

        client = BinanceClient().get_client()

        typer.echo("\n===== ORDER SUMMARY =====")
        typer.echo(f"Symbol: {symbol}")
        typer.echo(f"Side: {side}")
        typer.echo(f"Type: {order_type}")
        typer.echo(f"Quantity: {quantity}")
        typer.echo(f"Price: {price}")

        response = place_order(
            client,
            symbol,
            side,
            order_type,
            quantity,
            price
        )

        typer.echo("\n===== ORDER RESPONSE =====")
        typer.echo(f"Order ID: {response.get('orderId')}")
        typer.echo(f"Status: {response.get('status')}")
        typer.echo(f"Executed Qty: {response.get('executedQty')}")
        typer.echo(f"Avg Price: {response.get('avgPrice', 'N/A')}")

        typer.echo("\n✅ Order placed successfully!")

    except Exception as e:
        typer.echo(f"\n❌ Error: {str(e)}")


if __name__ == "__main__":
    app()