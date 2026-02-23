import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom';
import { useState, useEffect } from 'react';
import Home from '../modules/public/pages/Home';
import Login from '../modules/auth/pages/Login';
import Dashboard from '../modules/dashboard/pages/Dashboard';
import PacientesPage from '../modules/pacientes/pages/PacientesPage';
import CitasPage from '../modules/citas/pages/CitasPage';
import TratamientosPage from '../modules/tratamientos/pages/TratamientosPage';
import HistorialPage from '../modules/historial/pages/HistorialPage';

// Componente para rutas protegidas
const PrivateRoute = ({ children }) => {
  const token = localStorage.getItem('token');
  return token ? children : <Navigate to="/login" />;
};

export default function AppRouter() {
  return (
    <BrowserRouter>
      <Routes>
        {/* Rutas públicas */}
        <Route path="/" element={<Home />} />
        <Route path="/login" element={<Login />} />

        {/* Rutas protegidas */}
        <Route path="/dashboard" element={
          <PrivateRoute>
            <Dashboard />
          </PrivateRoute>
        } />

        <Route path="/pacientes" element={
          <PrivateRoute>
            <PacientesPage />
          </PrivateRoute>
        } />

        <Route path="/citas" element={
          <PrivateRoute>
            <CitasPage />
          </PrivateRoute>
        } />

        <Route path="/tratamientos" element={
          <PrivateRoute>
            <TratamientosPage />
          </PrivateRoute>
        } />

        <Route path="/historial" element={
          <PrivateRoute>
            <HistorialPage />
          </PrivateRoute>
        } />

        {/* Ruta para HU-04: Registro de tratamiento específico */}
        <Route path="/tratamientos/nuevo" element={
          <PrivateRoute>
            <TratamientosPage modo="nuevo" />
          </PrivateRoute>
        } />

        <Route path="/tratamientos/:id" element={
          <PrivateRoute>
            <TratamientosPage modo="editar" />
          </PrivateRoute>
        } />

        {/* Ruta para ver historial de un paciente específico */}
        <Route path="/historial/paciente/:pacienteId" element={
          <PrivateRoute>
            <HistorialPage />
          </PrivateRoute>
        } />

        {/* Ruta por defecto - redirigir a home si no coincide ninguna */}
        <Route path="*" element={<Navigate to="/" />} />
      </Routes>
    </BrowserRouter>
  );
}