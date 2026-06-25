async def fetch_dynamic_page(page, url: str) -> str:
    await page.goto(url, wait_until="networkidle")
    return await page.content()
