import React from 'react';
import { Link } from 'react-router-dom';

export default function Home() {
  return (
    <div className="min-h-screen bg-gray-50">
      <div className="max-w-7xl mx-auto py-12 px-4 sm:px-6 lg:px-8">
        <h1 className="text-4xl font-bold text-center text-gray-900">
          SistemOdoo
        </h1>
        <p className="mt-4 text-xl text-center text-gray-600">
          Sistema de Gestión para Consultorio Dental
        </p>
        <div className="mt-8 flex justify-center">
          <Link
            to="/login"
            className="inline-flex items-center px-6 py-3 border border-transparent text-base font-medium rounded-md text-white bg-blue-600 hover:bg-blue-700"
          >
            Iniciar sesión
          </Link>
        </div>
      </div>
    </div>
  );
}