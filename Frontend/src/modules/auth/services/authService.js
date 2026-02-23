import api from '../../../core/api';

export const authService = {
  async login(email, password) {
    try {
      // Cambia de '/auth/Login' a '/auth/login' (minúscula)
      const response = await api.post('/auth/login', { email, password });
      console.log('Respuesta del servidor:', response.data);
      
      if (response.data.token) {
        localStorage.setItem('token', response.data.token);
        localStorage.setItem('user', JSON.stringify(response.data.usuario));
      }
      return response.data;
    } catch (error) {
      console.error('Error en login:', error.response?.data || error.message);
      throw error.response?.data || error;
    }
  },

  logout() {
    localStorage.removeItem('token');
    localStorage.removeItem('user');
  },

  getCurrentUser() {
    const user = localStorage.getItem('user');
    return user ? JSON.parse(user) : null;
  },

  getToken() {
    return localStorage.getItem('token');
  }
};