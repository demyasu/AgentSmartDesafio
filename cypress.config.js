const { defineConfig } = require('cypress');

module.exports = defineConfig({
  // Valor público: o modo do laboratório. CLI --expose sobrescreve este padrão.
  expose: {
    LAB_MODE: 'vulnerable',
  },
  e2e: {
    baseUrl: 'http://127.0.0.1:5000',
    specPattern: 'cypress/e2e/**/*.cy.js',
    supportFile: false,
    defaultCommandTimeout: 8000,
    video: true,
    // Mantém as evidências do modo anterior quando o segundo modo roda.
    trashAssetsBeforeRuns: false,
    videosFolder: 'evidence/videos',
    screenshotsFolder: 'evidence/screenshots',
    screenshotOnRunFailure: true,
  },
});
