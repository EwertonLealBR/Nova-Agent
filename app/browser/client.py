import os
from typing import Any

from playwright.async_api import (
    Browser,
    BrowserContext,
    Page,
    Playwright,
    async_playwright,
)


class BrowserClient:

    def __init__(self):
        self.playwright: Playwright | None = None
        self.browser: Browser | None = None
        self.context: BrowserContext | None = None
        self.page: Page | None = None

        self.headless = (
            os.getenv("NOVA_BROWSER_HEADLESS", "false").lower()
            == "true"
        )

        self._element_refs: dict[str, str] = {}

    async def start(self):
        if self.page is not None:
            return

        self.playwright = await async_playwright().start()

        self.browser = await self.playwright.chromium.launch(
            headless=self.headless,
        )

        self.context = await self.browser.new_context(
            viewport={
                "width": 1440,
                "height": 900,
            }
        )

        self.page = await self.context.new_page()

    async def close(self):
        if self.browser is not None:
            await self.browser.close()

        if self.playwright is not None:
            await self.playwright.stop()

        self.playwright = None
        self.browser = None
        self.context = None
        self.page = None
        self._element_refs = {}

    async def navigate(self, url: str) -> str:
        await self.start()

        assert self.page is not None

        await self.page.goto(
            url,
            wait_until="domcontentloaded",
            timeout=30000,
        )

        return await self.observe()

    async def observe(self) -> str:
        await self.start()

        assert self.page is not None

        self._element_refs = {}

        elements = await self.page.locator(
            "a, button, input, textarea, select, "
            "[role='button'], [role='link'], [role='textbox']"
        ).all()

        interactive = []

        for index, element in enumerate(elements, start=1):

            if not await element.is_visible():
                continue

            ref = str(index)

            try:
                tag = await element.evaluate(
                    "(el) => el.tagName.toLowerCase()"
                )

                text = (
                    await element.inner_text(
                        timeout=1000
                    )
                ).strip()
            except Exception:
                text = ""

            try:
                aria = await element.get_attribute(
                    "aria-label"
                )
            except Exception:
                aria = None

            try:
                placeholder = await element.get_attribute(
                    "placeholder"
                )
            except Exception:
                placeholder = None

            try:
                href = await element.get_attribute(
                    "href"
                )
            except Exception:
                href = None

            description = (
                aria
                or placeholder
                or text
                or href
                or tag
            )

            description = " ".join(
                description.split()
            )

            if len(description) > 150:
                description = description[:150] + "..."

            self._element_refs[ref] = (
                f"nova-ref-{ref}"
            )

            try:
                await element.evaluate(
                    """
                    (el, ref) => {
                        el.setAttribute(
                            "data-nova-ref",
                            ref
                        );
                    }
                    """,
                    ref,
                )
            except Exception:
                continue

            interactive.append(
                f"[{ref}] {tag}: {description}"
            )

        try:
            title = await self.page.title()
        except Exception:
            title = ""

        try:
            url = self.page.url
        except Exception:
            url = ""

        try:
            body_text = await self.page.locator(
                "body"
            ).inner_text(timeout=3000)

            body_text = " ".join(
                body_text.split()
            )

        except Exception:
            body_text = ""
        if len(body_text) > 2000:
            body_text = body_text[:2000] + "..."
        if len(interactive) > 80:
            interactive = interactive[:80]
            interactive.append("... more interactive elements omitted ...")
        result = [
            f"PAGE TITLE: {title}",
            f"URL: {url}",
            "",
            "INTERACTIVE ELEMENTS:",
        ]

        if interactive:
            result.extend(interactive)
        else:
            result.append(
                "No visible interactive elements found."
            )

        result.extend(
            [
                "",
                "VISIBLE PAGE TEXT:",
                body_text or "(no visible text)",
            ]
        )

        return "\n".join(result)

    async def click(self, element_ref: str) -> str:
        await self.start()

        assert self.page is not None

        ref = element_ref.strip()

        if ref not in self._element_refs:
            raise ValueError(
                f"Unknown browser element reference: {ref}. "
                "Call browser_observe first."
            )

        element = self.page.locator(
            f'[data-nova-ref="{ref}"]'
        ).first

        await element.click(
            timeout=15000
        )

        await self.page.wait_for_load_state(
            "domcontentloaded",
            timeout=10000,
        )

        return await self.observe()

    async def type_text(
        self,
        element_ref: str,
        text: str,
    ) -> str:
        await self.start()

        assert self.page is not None

        ref = element_ref.strip()

        if ref not in self._element_refs:
            raise ValueError(
                f"Unknown browser element reference: {ref}. "
                "Call browser_observe first."
            )

        element = self.page.locator(
            f'[data-nova-ref="{ref}"]'
        ).first

        await element.fill(
            text,
            timeout=15000,
        )

        return await self.observe()

    async def press(self, key: str) -> str:
        await self.start()

        assert self.page is not None

        await self.page.keyboard.press(key)

        await self.page.wait_for_load_state(
            "domcontentloaded",
            timeout=10000,
        )

        return await self.observe()

    async def scroll(
        self,
        direction: str = "down",
        amount: int = 700,
    ) -> str:
        await self.start()

        assert self.page is not None

        direction = direction.lower()

        if direction == "up":
            amount = -abs(amount)
        else:
            amount = abs(amount)

        await self.page.mouse.wheel(
            0,
            amount,
        )

        return await self.observe()

    async def back(self) -> str:
        await self.start()

        assert self.page is not None

        await self.page.go_back(
            wait_until="domcontentloaded",
            timeout=15000,
        )

        return await self.observe()

    async def forward(self) -> str:
        await self.start()

        assert self.page is not None

        await self.page.go_forward(
            wait_until="domcontentloaded",
            timeout=15000,
        )

        return await self.observe()


browser_client = BrowserClient()