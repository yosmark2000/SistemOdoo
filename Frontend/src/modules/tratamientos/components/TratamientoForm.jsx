import React, { useState, useEffect } from 'react';
import { tratamientoService } from '../services/tratamientoService';
import { citaService } from '../../../citas/services/citaService';

const TratamientoForm = ({ tratamientoId, onSuccess, onCancel }) => {
  const [formData, setFormData] = useState({
    cita_id: '',
    descripcion: '',
    diagnostico: '',
    monto_cobrado: '',
    observaciones: '',
    diente: '',
    cuadrante: ''
  });
  const [citas, setCitas] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  useEffect(() => {
    cargarCitasCompletadas();
    if (tratamientoId) {
      cargarTratamiento();
    }
  }, [tratamientoId]);

  const cargarCitasCompletadas = async () => {
    try {
      const data = await citaService.getAll({ estado: 'COMPLETADA' });
      setCitas(data);
    } catch (err) {
      console.error('Error cargando citas:', err);
    }
  };

  const cargarTratamiento = async () => {
    try {
      const data = await tratamientoService.getById(tratamientoId);
      setFormData(data);
    } catch (err) {
      setError('Error cargando tratamiento');
    }
  };

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({ ...prev, [name]: value }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError('');

    try {
      if (tratamientoId) {
        await tratamientoService.update(tratamientoId, formData);
      } else {
        await tratamientoService.create(formData);
      }
      onSuccess();
    } catch (err) {
      setError(err.response?.data?.detail || 'Error al guardar tratamiento');
    } finally {
      setLoading(false);
    }
  };

  return (
    <form onSubmit={handleSubmit} className="space-y-4">
      <h2 className="text-xl font-bold">
        {tratamientoId ? 'Editar Tratamiento' : 'Nuevo Tratamiento'}
      </h2>

      {error && (
        <div className="bg-red-100 text-red-700 p-3 rounded">
          {error}
        </div>
      )}

      {!tratamientoId && (
        <div>
          <label className="block text-sm font-medium mb-1">Cita *</label>
          <select
            name="cita_id"
            value={formData.cita_id}
            onChange={handleChange}
            required
            className="w-full px-3 py-2 border rounded"
          >
            <option value="">Seleccione una cita completada</option>
            {citas.map(cita => (
              <option key={cita.id} value={cita.id}>
                {new Date(cita.fecha_hora).toLocaleDateString()} - {cita.motivo}
              </option>
            ))}
          </select>
        </div>
      )}

      <div>
        <label className="block text-sm font-medium mb-1">Descripción *</label>
        <textarea
          name="descripcion"
          value={formData.descripcion}
          onChange={handleChange}
          required
          rows="3"
          className="w-full px-3 py-2 border rounded"
          placeholder="Descripción del tratamiento realizado"
        />
      </div>

      <div>
        <label className="block text-sm font-medium mb-1">Diagnóstico</label>
        <textarea
          name="diagnostico"
          value={formData.diagnostico}
          onChange={handleChange}
          rows="2"
          className="w-full px-3 py-2 border rounded"
          placeholder="Diagnóstico (opcional)"
        />
      </div>

      <div>
        <label className="block text-sm font-medium mb-1">Monto Cobrado *</label>
        <input
          type="number"
          name="monto_cobrado"
          value={formData.monto_cobrado}
          onChange={handleChange}
          required
          min="0"
          step="0.01"
          className="w-full px-3 py-2 border rounded"
          placeholder="0.00"
        />
      </div>

      <div className="grid grid-cols-2 gap-4">
        <div>
          <label className="block text-sm font-medium mb-1">Diente</label>
          <input
            type="text"
            name="diente"
            value={formData.diente}
            onChange={handleChange}
            className="w-full px-3 py-2 border rounded"
            placeholder="Ej: 14"
          />
        </div>
        <div>
          <label className="block text-sm font-medium mb-1">Cuadrante</label>
          <input
            type="text"
            name="cuadrante"
            value={formData.cuadrante}
            onChange={handleChange}
            className="w-full px-3 py-2 border rounded"
            placeholder="Ej: superior"
          />
        </div>
      </div>

      <div>
        <label className="block text-sm font-medium mb-1">Observaciones</label>
        <textarea
          name="observaciones"
          value={formData.observaciones}
          onChange={handleChange}
          rows="2"
          className="w-full px-3 py-2 border rounded"
          placeholder="Observaciones adicionales"
        />
      </div>

      <div className="flex justify-end space-x-2 pt-4">
        <button
          type="button"
          onClick={onCancel}
          className="px-4 py-2 border rounded hover:bg-gray-50"
        >
          Cancelar
        </button>
        <button
          type="submit"
          disabled={loading}
          className="px-4 py-2 bg-blue-600 text-white rounded hover:bg-blue-700 disabled:opacity-50"
        >
          {loading ? 'Guardando...' : (tratamientoId ? 'Actualizar' : 'Guardar')}
        </button>
      </div>
    </form>
  );
};

export default TratamientoForm;