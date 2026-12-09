
import { defineConfig } from 'vite';

export default defineConfig({
  server: {
    proxy: {
      '/api': 'http://127.0.0.1:8000',
    },
    watch: {
      ignored: [
        '**/.pytest-tmp/**',
        '**/_pytest_diag_tmp/**',
      ],
    },
  },
});
