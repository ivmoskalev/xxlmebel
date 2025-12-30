import smtplib
from decimal import Decimal
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

from app.config import settings
from app.logging_config import get_logger

logger = get_logger(__name__)


def send_order_confirmation_email(
    customer_email: str,
    order_id: int,
    items: list[tuple[str, Decimal]],
    total: Decimal,
) -> None:
    """
    Send order confirmation email to customer.

    Args:
        customer_email: Customer's email address
        order_id: Order ID
        items: List of tuples (item_name, item_price)
        total: Total order amount
    """
    try:
        # Create message
        msg = MIMEMultipart("alternative")
        msg["Subject"] = f"Order Confirmation #{order_id} - Furniture Store"
        msg["From"] = settings.SMTP_FROM_EMAIL
        msg["To"] = customer_email

        # Create email body
        text_body = _create_text_body(order_id, items, total)
        html_body = _create_html_body(order_id, items, total)

        # Attach both plain text and HTML versions
        msg.attach(MIMEText(text_body, "plain"))
        msg.attach(MIMEText(html_body, "html"))

        # Send email
        with smtplib.SMTP(settings.SMTP_HOST, settings.SMTP_PORT) as server:
            server.sendmail(settings.SMTP_FROM_EMAIL, customer_email, msg.as_string())

        logger.info(f"Order confirmation email sent to {customer_email} for order #{order_id}")

    except Exception as e:
        logger.error(f"Failed to send order confirmation email to {customer_email}: {e}")
        # Don't raise - email failure shouldn't break order creation


def _create_text_body(order_id: int, items: list[tuple[str, Decimal]], total: Decimal) -> str:
    """Create plain text email body."""
    lines = [
        f"Order Confirmation #{order_id}",
        "",
        "Thank you for your order!",
        "",
        "Order Details:",
        "-" * 50,
    ]

    for item_name, item_price in items:
        lines.append(f"{item_name} - ${item_price:.2f}")

    lines.extend(
        [
            "-" * 50,
            f"Total: ${total:.2f}",
            "",
            "We will process your order shortly.",
            "",
            "Best regards,",
            "Furniture Store Team",
        ]
    )

    return "\n".join(lines)


def _create_html_body(order_id: int, items: list[tuple[str, Decimal]], total: Decimal) -> str:
    """Create HTML email body."""
    items_html = "".join(
        f"""
        <tr>
            <td style="padding: 8px; border-bottom: 1px solid #ddd;">{item_name}</td>
            <td style="padding: 8px; border-bottom: 1px solid #ddd; text-align: right;">
                ${item_price:.2f}
            </td>
        </tr>
        """
        for item_name, item_price in items
    )

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="utf-8">
        <title>Order Confirmation</title>
    </head>
    <body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
        <div style="max-width: 600px; margin: 0 auto; padding: 20px;">
            <h1 style="color: #2c3e50;">Order Confirmation #{order_id}</h1>
            <p>Thank you for your order!</p>

            <h2 style="color: #34495e; margin-top: 30px;">Order Details:</h2>
            <table style="width: 100%; border-collapse: collapse; margin: 20px 0;">
                <thead>
                    <tr style="background-color: #f8f9fa;">
                        <th style="padding: 12px; text-align: left; border-bottom: 2px solid #ddd;">
                            Item
                        </th>
                        <th style="padding: 12px; text-align: right; border-bottom: 2px solid #ddd;">
                            Price
                        </th>
                    </tr>
                </thead>
                <tbody>
                    {items_html}
                </tbody>
                <tfoot>
                    <tr style="font-weight: bold; background-color: #f8f9fa;">
                        <td style="padding: 12px; border-top: 2px solid #ddd;">Total</td>
                        <td style="padding: 12px; text-align: right; border-top: 2px solid #ddd;">
                            ${total:.2f}
                        </td>
                    </tr>
                </tfoot>
            </table>

            <p style="margin-top: 30px;">We will process your order shortly.</p>

            <p style="margin-top: 20px;">
                Best regards,<br>
                <strong>Furniture Store Team</strong>
            </p>
        </div>
    </body>
    </html>
    """
