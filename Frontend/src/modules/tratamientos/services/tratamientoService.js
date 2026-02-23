import api from '../../../core/api';

export const tratamientoService = {
  async getAll(params = {}) {
    const response = await api.get('/tratamientos', { params });
    return response.data;
  },

  async getById(id) {
    const response = await api.get(`/tratamientos/${id}`);
    return response.data;
  },

  async getByCitaId(citaId) {
    const response = await api.get(`/tratamientos/cita/${citaId}`);
    return response.data;
  },

  async create(data) {
    const response = await api.post('/tratamientos', data);
    return response.data;
  },

  async update(id, data) {
    const response = await api.put(`/tratamientos/${id}`, data);
    return response.data;
  },

  async delete(id) {
    const response = await api.delete(`/tratamientos/${id}`);
    return response.data;
  },
};