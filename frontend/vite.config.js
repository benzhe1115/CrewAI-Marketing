import react from '@vitejs/plugin-react';
import { defineConfig } from 'vite';

export default defineConfig({
  plugins: [react()],
  server: {
    port: 3000,
    proxy: {
      '/v1': {
        target: 'http://localhost:8012',
        changeOrigin: true,
      },
      '/health': {
        target: 'http://localhost:8012',
        changeOrigin: true,
      },
    },
  },
});
