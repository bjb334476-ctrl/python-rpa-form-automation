from collections.abc import Iterator
from contextlib import contextmanager

from playwright.sync_api import Page, sync_playwright


class Navegador:
    def __init__(self, headless: bool = False) -> None:
        self._headless = headless

    @contextmanager
    def acessar(self, url: str) -> Iterator[Page]:
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(headless=self._headless)
            try:
                pagina = browser.new_page()
                pagina.goto(url)
                yield pagina
            finally:
                browser.close()
