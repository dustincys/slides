const {defineConfig} = require('@playwright/test');
module.exports = defineConfig({
  testDir: './tests',
  timeout: 45000,
  retries: 0,
  workers: 2,
  reporter: [['list'], ['html', {open: 'never'}]],
  use: {baseURL: 'http://127.0.0.1:8765', screenshot: 'only-on-failure'},
  projects: [
    {name: 'chromium-desktop', use: {browserName: 'chromium', viewport: {width: 1440, height: 1000}}},
    {name: 'chromium-mobile', use: {browserName: 'chromium', viewport: {width: 390, height: 844}}},
    {name: 'firefox-desktop', use: {browserName: 'firefox', viewport: {width: 1440, height: 1000}}},
    {name: 'firefox-mobile', use: {browserName: 'firefox', viewport: {width: 390, height: 844}}}
  ],
  webServer: {command: 'python3 scripts/serve_test_site.py', url: 'http://127.0.0.1:8765', reuseExistingServer: false}
});
