import React from 'react';

const AuthLayout = ({ children }) => {
  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-600 to-blue-800 flex items-center justify-center p-4">
      <div className="bg-white rounded-2xl shadow-2xl p-8 w-full max-w-md">
        {/* Logo o título */}
        <div className="text-center mb-8">
          <h1 className="text-3xl font-bold text-gray-900">DentalCare</h1>
          <p className="text-gray-600 mt-2">Sistema de Gestión Odontológica</p>
        </div>
        
        {/* Contenido (formulario de login, etc.) */}
        {children}
        
        {/* Footer */}
        <div className="mt-8 text-center text-sm text-gray-500">
          &copy; 2024 DentalCare. Todos los derechos reservados.
        </div>
      </div>
    </div>
  );
};

export default AuthLayout;