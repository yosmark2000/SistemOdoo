import api from '../../../core/api';

export const pacienteService = {
  async getAll(params = {}) {
    const response = await api.get('/pacientes', { params });
    return response.data;
  },

  async getById(id) {
    const response = await api.get(`/pacientes/${id}`);
    return response.data;
  },

  async create(data) {
    const response = await api.post('/pacientes', data);
    return response.data;
  },

  async update(id, data) {
    const response = await api.put(`/pacientes/${id}`, data);
    return response.data;
  },

  async delete(id) {
    const response = await api.delete(`/pacientes/${id}`);
    return response.data;
  },
};