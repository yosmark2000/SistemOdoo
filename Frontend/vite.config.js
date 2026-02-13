import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  server: {
    port: 5174,
    strictPort: false,  // ✅ CAMBIADO: false permite cambiar de puerto
    host: true,
    open: false,         // ✅ Abre el navegador automáticamente
    hmr: {
      overlay: true     // Muestra errores en el navegador
    }
  },
  preview: {
    port: 5174,
    strictPort: false
  }
})
