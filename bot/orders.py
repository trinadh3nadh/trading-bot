from loguru import logger
import time


def place_order(client, symbol, side, order_type, quantity, price=None):
    try:
        # Validation
        if symbol == "BTCUSDT" and quantity < 0.002:
            raise ValueError("Quantity too small. Minimum ~0.002 BTC required (≈100 USDT)")

        logger.info(f"Placing order: {symbol} {side} {order_type} {quantity} {price}")

        # Place order
        if order_type == "MARKET":
            response = client.futures_create_order(
                symbol=symbol,
                side=side,
                type=order_type,
                quantity=quantity
            )

        elif order_type == "LIMIT":
            if not price:
                raise ValueError("Price required for LIMIT order")

            response = client.futures_create_order(
                symbol=symbol,
                side=side,
                type=order_type,
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )

        logger.info(f"Initial Response: {response}")

        order_id = response.get("orderId")

        # ⏳ WAIT FOR EXECUTION (important for testnet)
        time.sleep(3)

        # 🔄 FETCH UPDATED ORDER STATUS
        updated = client.futures_get_order(
            symbol=symbol,
            orderId=order_id
        )

        logger.info(f"Updated Response: {updated}")

        return updated

    except Exception as e:
        logger.error(f"Error placing order: {str(e)}")
        raise