const { defineConfig } = require('@playwright/test');

const port = 5193;
const python = process.env.PYTHON || 'python';

module.exports = defineConfig({
  testDir: './tests',
  reporter: 'list',
  use: { baseURL: `http://127.0.0.1:${port}/`, trace: 'retain-on-failure' },
  webServer: {
    command: `"${python}" -m http.server ${port} --bind 127.0.0.1 --directory docs`,
    url: `http://127.0.0.1:${port}/index.html`,
    reuseExistingServer: false,
  },
  projects: [
    { name: 'desktop', use: { viewport: { width: 1440, height: 900 } } },
    { name: 'mobile', use: { viewport: { width: 375, height: 812 }, hasTouch: true, isMobile: true } },
  ],
});
