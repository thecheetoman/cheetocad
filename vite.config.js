import { defineConfig } from 'vite'
import { resolve } from 'path';

export default defineConfig(({ mode }) => {
  return {
    base: mode === 'production' ? '/cheetocad/' : '/',
    build: {
      rollupOptions: {
        input: {
          main: resolve(__dirname, 'index.html'),
          macropad: resolve(import.meta.dirname, 'public/gooberPad.html'),
        },
      },
    },
  };
});
