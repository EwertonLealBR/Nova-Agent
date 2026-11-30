from app.browser.client import browser_client


async def browser_navigate(url: str):
    """Open a URL in Nova's browser."""

    return await browser_client.navigate(url)


async def browser_observe():
    """Inspect the current browser page and return visible content and interactive elements."""

    return await browser_client.observe()


async def browser_click(element_ref: str):
    """Click an interactive element identified by browser_observe."""

    return await browser_client.click(
        element_ref=element_ref
    )


async def browser_type(
    element_ref: str,
    text: str,
):
    """Type text into an interactive element identified by browser_observe."""

    return await browser_client.type_text(
        element_ref=element_ref,
        text=text,
    )


async def browser_press(key: str):
    """Press a keyboard key in the browser."""

    return await browser_client.press(
        key=key
    )


async def browser_scroll(
    direction: str = "down",
    amount: int = 700,
):
    """Scroll the current browser page."""

    return await browser_client.scroll(
        direction=direction,
        amount=amount,
    )


async def browser_back():
    """Navigate back in browser history."""

    return await browser_client.back()


async def browser_forward():
    """Navigate forward in browser history."""

    return await browser_client.forward()


async def browser_close():
    """Close Nova's browser."""

    await browser_client.close()

    return "Browser closed."