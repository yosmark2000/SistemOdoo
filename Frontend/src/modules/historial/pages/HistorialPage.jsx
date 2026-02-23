import React from 'react';

export default function HistorialPage() {
  return (
    <div className="min-h-screen bg-gray-100">
      <nav className="bg-white shadow-sm">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between h-16">
            <div className="flex items-center">
              <h1 className="text-xl font-semibold">Historial Clínico</h1>
              <button
                onClick={() => window.history.back()}
                className="ml-4 px-3 py-1 text-sm bg-gray-200 rounded hover:bg-gray-300"
              >
                Volver
              </button>
            </div>
          </div>
        </div>
      </nav>
      <div className="max-w-7xl mx-auto py-6 sm:px-6 lg:px-8">
        <div className="bg-white overflow-hidden shadow-sm sm:rounded-lg p-6">
          <p className="text-gray-600">Seleccione un paciente para ver su historial</p>
        </div>
      </div>
    </div>
  );
}
