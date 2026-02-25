import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';

// Layouts
import MainLayout from '../components/layout/MainLayout';
import AuthLayout from '../components/layout/AuthLayout';

// Páginas públicas
import HomePage from '../pages/home/HomePage';
import Login from '../pages/auth/Login';

// Páginas privadas
import Dashboard from '../pages/dashboard/Dashboard';
import PacientesPage from '../pages/pacientes/PacientesPage';
import CitasPage from '../pages/citas/CitasPage';
import TratamientosPage from '../pages/tratamientos/TratamientosPage';
import HistorialPage from '../pages/historial/HistorialPage';
import SolicitudesPage from '../pages/solicitudes/SolicitudesPage';

// Ruta privada - requiere autenticación
const PrivateRoute = ({ children }) => {
  const { isAuthenticated, loading } = useAuth();
  
  if (loading) return <div className="flex items-center justify-center h-screen">Cargando...</div>;
  
  return isAuthenticated ? children : <Navigate to="/login" />;
};

export const AppRouter = () => {
  return (
    <BrowserRouter>
      <Routes>
        {/* ✅ RUTA PRINCIPAL - HOME CON CARRUSEL */}
        <Route path="/" element={<HomePage />} />
        
        {/* ✅ LOGIN - Sin protección */}
        <Route path="/login" element={<AuthLayout><Login /></AuthLayout>} />
        
        {/* ✅ RUTAS PRIVADAS (protegidas) */}
        <Route path="/dashboard" element={
          <PrivateRoute>
            <MainLayout><Dashboard /></MainLayout>
          </PrivateRoute>
        } />
        
        <Route path="/pacientes" element={
          <PrivateRoute>
            <MainLayout><PacientesPage /></MainLayout>
          </PrivateRoute>
        } />
        
        <Route path="/citas" element={
          <PrivateRoute>
            <MainLayout><CitasPage /></MainLayout>
          </PrivateRoute>
        } />
        
        <Route path="/tratamientos" element={
          <PrivateRoute>
            <MainLayout><TratamientosPage /></MainLayout>
          </PrivateRoute>
        } />
        
        <Route path="/historial" element={
          <PrivateRoute>
            <MainLayout><HistorialPage /></MainLayout>
          </PrivateRoute>
        } />
        
        <Route path="/solicitudes" element={
          <PrivateRoute>
            <MainLayout><SolicitudesPage /></MainLayout>
          </PrivateRoute>
        } />
        
        {/* Ruta por defecto - redirige a home */}
        <Route path="*" element={<Navigate to="/" />} />
      </Routes>
    </BrowserRouter>
  );
};