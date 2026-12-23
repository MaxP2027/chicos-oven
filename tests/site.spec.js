const { test, expect } = require('@playwright/test');
const { AxeBuilder } = require('@axe-core/playwright');

const routes = ['index', 'menu', 'donuts', 'custom-donuts-gallery', 'about-us',
  'contact-us', 'privacy-policy', 'terms-and-conditions'];

test('menu shortcuts reach the right food, prices and allergy notice', async ({ page }) => {
  await page.goto('index.html');
  await page.getByRole('link', { name: 'Pizza by the Slice' }).click();
  await expect(page).toHaveURL(/menu\.html#pizza$/);
  await expect(page.locator('#pizza')).toBeInViewport();
  await expect(page.locator('#pizza')).toContainText('$4.00');
  await expect(page.locator('.allergens')).toContainText('share equipment');
  await expect(page.locator('.partner-list a')).toHaveCount(3);
});

test('browse flavors both ways, then open the right section', async ({ page }) => {
  await page.goto('index.html');
  const next = page.getByRole('button', { name: 'Next donut' });
  await next.click();
  await expect(page.locator('.dial a')).toHaveText('Cherry Bomb');
  await next.press('ArrowRight');
  await expect(page.locator('.dial a')).toHaveText('Peanut Overload');
  await next.click();
  await expect(page.locator('.dial a')).toHaveText('Chocolate Glazed');
  await page.getByRole('button', { name: 'Previous donut' }).click();
  await page.locator('.dial a').click();
  await expect(page).toHaveURL(/donuts\.html#peanut$/);
  await expect(page.getByRole('heading', { name: 'Peanut Overload' })).toBeInViewport();
});

test('gallery provides next, previous, Escape and focus return', async ({ page }) => {
  await page.goto('custom-donuts-gallery.html');
  const first = page.locator('.gallery a').first();
  await first.focus();
  await first.press('Enter');
  await expect(page.getByRole('dialog')).toBeVisible();
  await page.getByRole('button', { name: 'Next photo' }).click();
  await expect(page.locator('figcaption')).toHaveText('Strawberry glaze');
  await page.keyboard.press('ArrowLeft');
  await expect(page.locator('figcaption')).toContainText('assorted box');
  await page.keyboard.press('Escape');
  await expect(first).toBeFocused();
  await first.click();
  await page.getByRole('button', { name: 'Close photo' }).click();
  await expect(page.getByRole('dialog')).toBeHidden();
});

test('navigation, contact and updates work without a test order', async ({ page, isMobile }) => {
  await page.goto('index.html');
  await page.keyboard.press('Tab');
  await expect(page.getByText('Skip to content')).toBeFocused();
  await expect(page.locator('.hero .button')).toBeInViewport();
  if (isMobile) {
    const toggle = page.getByRole('button', { name: 'Navigation' });
    await expect(page.locator('#navigation')).toBeHidden();
    await toggle.tap();
    await expect(page.locator('#navigation')).toBeVisible();
    await page.keyboard.press('Escape');
    await expect(toggle).toBeFocused();
    await expect(page.locator('#navigation')).toBeHidden();
    await toggle.tap();
  }
  await page.locator('#navigation').getByText('Contact').click();
  await expect(page.locator('address').first()).toContainText('3023 E 83rd Street');
  await expect(page.locator('.call')).toHaveAttribute('href', 'tel:+17737562328');
  await expect(page.getByRole('link', { name: 'Get updates', exact: true }))
    .toHaveAttribute('href', /^https:\/\/lp\.constantcontactpages\.com\//);
  await page.getByText('Is there a Chico’s Oven app?').click();
  await expect(page.getByRole('link', { name: 'Android' })).toBeVisible();
  if (isMobile) await expect(page.locator('.quick a')).toBeInViewport();
});

test('menu remains available without JavaScript', async ({ browser, baseURL, viewport }) => {
  const page = await browser.newPage({ javaScriptEnabled: false, baseURL, viewport });
  await page.goto('index.html');
  await page.locator('#navigation').getByText('Menu', { exact: true }).click();
  await expect(page.getByRole('heading', { name: 'Our menu' })).toBeVisible();
  await page.close();
});

for (const route of routes) {
  test(`${route} fits the viewport and passes automated accessibility checks`, async ({ page }) => {
    const errors = [];
    page.on('pageerror', error => errors.push(error.message));
    page.on('response', response => {
      if (response.status() >= 400) errors.push(response.url());
    });
    await page.emulateMedia({ reducedMotion: 'reduce' });
    await page.goto(route + '.html');
    await page.evaluate(() => document.fonts.ready);
    await expect(page.locator('h1')).toHaveCount(1);
    expect(await page.evaluate(() => document.documentElement.scrollWidth - innerWidth)).toBeLessThanOrEqual(0);
    await page.evaluate(() => Promise.all([...document.images]
      .filter(image => image.hasAttribute('src')).map(image => {
        image.loading = 'eager';
        return image.decode().catch(() => { throw new Error('Could not decode ' + image.src); });
      })));
    expect(errors).toEqual([]);
    const { violations } = await new AxeBuilder({ page })
      .withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa']).analyze();
    expect(violations.map(v => [v.id, v.nodes.map(n => n.target)])).toEqual([]);
  });
}
