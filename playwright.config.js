const { defineConfig } = require('@playwright/test');

const port = 5194;
const python = process.env.PYTHON || 'python';

module.exports = defineConfig({
  testDir: './tests',
  reporter: 'list',
  workers: 2,
  use: { baseURL: `http://127.0.0.1:${port}/`, screenshot: 'only-on-failure' },
  webServer: {
    command: `"${python}" tests/serve.py ${port}`,
    url: `http://127.0.0.1:${port}/index.html`,
    reuseExistingServer: false,
    stderr: 'ignore',
  },
  projects: [
    { name: 'desktop', use: { viewport: { width: 1440, height: 900 } } },
    { name: 'mobile', use: { viewport: { width: 375, height: 812 }, hasTouch: true, isMobile: true } },
  ],
});
