import api from '../../../core/api';

export const citaService = {
  async getAll(params = {}) {
    const response = await api.get('/citas', { params });
    return response.data;
  },

  async getById(id) {
    const response = await api.get(`/citas/${id}`);
    return response.data;
  },

  async create(data) {
    const response = await api.post('/citas', data);
    return response.data;
  },

  async update(id, data) {
    const response = await api.put(`/citas/${id}`, data);
    return response.data;
  },

  async delete(id) {
    const response = await api.delete(`/citas/${id}`);
    return response.data;
  },
};