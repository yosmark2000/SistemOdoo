import React, { useState, useEffect, useRef } from 'react';
import { Link, useNavigate, useLocation } from 'react-router-dom';
import { 
  Bars3Icon, 
  XMarkIcon,
  UserCircleIcon,
  ArrowRightOnRectangleIcon,
  CalendarIcon,
  UsersIcon,
  ClipboardDocumentListIcon,
  HomeIcon,
  ChevronDownIcon,
  BellIcon,
  Cog6ToothIcon,
  DocumentTextIcon  // Icono para historial
} from '@heroicons/react/24/outline';

const Navbar = () => {
  const [isOpen, setIsOpen] = useState(false);
  const [scrolled, setScrolled] = useState(false);
  const [user, setUser] = useState(null);
  const [showUserMenu, setShowUserMenu] = useState(false);
  const [notifications, setNotifications] = useState(3);
  const userMenuRef = useRef(null);
  const navigate = useNavigate();
  const location = useLocation();

  // Detectar scroll para cambiar estilo
  useEffect(() => {
    const handleScroll = () => {
      setScrolled(window.scrollY > 20);
    };
    window.addEventListener('scroll', handleScroll);
    
    // Cargar usuario del localStorage
    const userData = localStorage.getItem('user');
    if (userData) {
      setUser(JSON.parse(userData));
    }
    
    return () => window.removeEventListener('scroll', handleScroll);
  }, []);

  // Cerrar menú al hacer clic fuera
  useEffect(() => {
    const handleClickOutside = (event) => {
      if (userMenuRef.current && !userMenuRef.current.contains(event.target)) {
        setShowUserMenu(false);
      }
    };
    document.addEventListener('mousedown', handleClickOutside);
    return () => document.removeEventListener('mousedown', handleClickOutside);
  }, []);

  const handleLogout = () => {
    localStorage.removeItem('token');
    localStorage.removeItem('user');
    setUser(null);
    setShowUserMenu(false);
    navigate('/');
    setIsOpen(false);
  };

  // Menú público (incluye Inicio de Sesión)
  const publicMenuItems = [
    { name: 'Inicio', path: '/', icon: HomeIcon },
    { name: 'Servicios', path: '/servicios', icon: ClipboardDocumentListIcon },
    { name: 'Nosotros', path: '/nosotros', icon: UsersIcon },
    { name: 'Contacto', path: '/contacto', icon: null },
  ];

  // Menú privado (cuando el usuario está logueado) - AHORA INCLUYE HISTORIAL
  const privateMenuItems = [
    { name: 'Dashboard', path: '/dashboard', icon: HomeIcon },
    { name: 'Pacientes', path: '/pacientes', icon: UsersIcon },
    { name: 'Citas', path: '/citas', icon: CalendarIcon },
    { name: 'Tratamientos', path: '/tratamientos', icon: ClipboardDocumentListIcon },
    { name: 'Historial', path: '/historial', icon: DocumentTextIcon }, // ✅ NUEVO BOTÓN HISTORIAL
  ];

  const isActive = (path) => location.pathname === path;

  return (
    <nav 
      className={`fixed w-full z-50 transition-all duration-500 ${
        scrolled 
          ? 'bg-white/95 backdrop-blur-md shadow-lg py-2' 
          : 'bg-white/80 backdrop-blur-sm shadow-md py-3'
      }`}
    >
      <div className="container mx-auto px-4">
        <div className="flex justify-between items-center">
          {/* Logo con animación mejorada */}
          <Link 
            to="/" 
            className="relative group"
            onClick={() => setIsOpen(false)}
          >
            <div className="absolute -inset-2 bg-gradient-to-r from-blue-600 to-purple-600 rounded-lg opacity-0 group-hover:opacity-20 blur transition-all duration-300" />
            <span className="relative text-2xl font-bold bg-gradient-to-r from-blue-600 to-purple-600 bg-clip-text text-transparent group-hover:scale-105 transition-transform inline-block">
              DentalCare
            </span>
          </Link>

          {/* Menú desktop */}
          <div className="hidden lg:flex items-center space-x-1">
            {/* Items según autenticación */}
            {(user ? privateMenuItems : publicMenuItems).map((item) => (
              <Link
                key={item.name}
                to={item.path}
                className={`relative px-4 py-2 rounded-lg transition-all duration-300 ${
                  isActive(item.path)
                    ? 'text-blue-600 bg-blue-50'
                    : 'text-gray-700 hover:text-blue-600 hover:bg-gray-50'
                }`}
              >
                <div className="flex items-center space-x-2">
                  {item.icon && <item.icon className="h-5 w-5" />}
                  <span className="font-medium">{item.name}</span>
                </div>
                
                {/* Indicador de página activa */}
                {isActive(item.path) && (
                  <span className="absolute bottom-0 left-1/2 transform -translate-x-1/2 w-1/2 h-0.5 bg-gradient-to-r from-blue-600 to-purple-600 rounded-full" />
                )}
              </Link>
            ))}

            {/* Botón Solicitar Cita (público) */}
            {!user && (
              <>
                <Link
                  to="/solicitar-cita"
                  className="ml-2 relative group overflow-hidden rounded-lg"
                >
                  <div className="absolute inset-0 bg-gradient-to-r from-blue-600 to-purple-600 opacity-0 group-hover:opacity-100 transition-opacity duration-300" />
                  <div className="relative px-5 py-2 bg-gradient-to-r from-blue-600 to-purple-600 text-white font-medium rounded-lg transform transition-all duration-300 group-hover:scale-105 group-hover:shadow-xl flex items-center space-x-2">
                    <CalendarIcon className="h-5 w-5" />
                    <span>Solicitar Cita</span>
                  </div>
                </Link>

                {/* ✅ NUEVO BOTÓN INICIAR SESIÓN (público) */}
                <Link
                  to="/login"
                  className="ml-2 relative group overflow-hidden rounded-lg"
                >
                  <div className="relative px-5 py-2 bg-white border-2 border-blue-600 text-blue-600 font-medium rounded-lg transform transition-all duration-300 hover:scale-105 hover:shadow-xl hover:bg-blue-50 flex items-center space-x-2">
                    <UserCircleIcon className="h-5 w-5" />
                    <span>Iniciar Sesión</span>
                  </div>
                </Link>
              </>
            )}

            {/* Dropdown de usuario si está autenticado */}
            {user ? (
              <div className="relative ml-4" ref={userMenuRef}>
                <button
                  onClick={() => setShowUserMenu(!showUserMenu)}
                  className="flex items-center space-x-2 bg-gradient-to-r from-gray-50 to-gray-100 hover:from-gray-100 hover:to-gray-200 rounded-full pl-2 pr-4 py-1 transition-all duration-300 border border-gray-200 hover:border-blue-200"
                >
                  <div className="relative">
                    <UserCircleIcon className="h-8 w-8 text-blue-600" />
                    {notifications > 0 && (
                      <span className="absolute -top-1 -right-1 w-5 h-5 bg-red-500 text-white text-xs flex items-center justify-center rounded-full animate-pulse">
                        {notifications}
                      </span>
                    )}
                  </div>
                  <span className="font-medium text-gray-700">
                    {user.username || 'Usuario'}
                  </span>
                  <ChevronDownIcon className={`h-4 w-4 text-gray-500 transition-transform duration-300 ${showUserMenu ? 'rotate-180' : ''}`} />
                </button>
                
                {/* Dropdown menu mejorado */}
                {showUserMenu && (
                  <div className="absolute right-0 mt-2 w-64 bg-white rounded-xl shadow-2xl border border-gray-100 overflow-hidden transform transition-all duration-300">
                    {/* Cabecera del dropdown */}
                    <div className="bg-gradient-to-r from-blue-600 to-purple-600 px-4 py-3">
                      <p className="text-white text-sm font-medium">Bienvenido,</p>
                      <p className="text-white font-bold truncate">{user.username || 'Usuario'}</p>
                    </div>
                    
                    <div className="py-2">
                      <Link
                        to="/perfil"
                        className="flex items-center space-x-3 px-4 py-3 text-gray-700 hover:bg-blue-50 hover:text-blue-600 transition-colors"
                        onClick={() => {
                          setShowUserMenu(false);
                          setIsOpen(false);
                        }}
                      >
                        <UserCircleIcon className="h-5 w-5" />
                        <span className="font-medium">Mi Perfil</span>
                      </Link>
                      
                      <Link
                        to="/notificaciones"
                        className="flex items-center justify-between px-4 py-3 text-gray-700 hover:bg-blue-50 hover:text-blue-600 transition-colors"
                        onClick={() => {
                          setShowUserMenu(false);
                          setIsOpen(false);
                        }}
                      >
                        <div className="flex items-center space-x-3">
                          <BellIcon className="h-5 w-5" />
                          <span className="font-medium">Notificaciones</span>
                        </div>
                        {notifications > 0 && (
                          <span className="bg-red-500 text-white text-xs px-2 py-1 rounded-full">
                            {notifications}
                          </span>
                        )}
                      </Link>
                      
                      <Link
                        to="/configuracion"
                        className="flex items-center space-x-3 px-4 py-3 text-gray-700 hover:bg-blue-50 hover:text-blue-600 transition-colors"
                        onClick={() => {
                          setShowUserMenu(false);
                          setIsOpen(false);
                        }}
                      >
                        <Cog6ToothIcon className="h-5 w-5" />
                        <span className="font-medium">Configuración</span>
                      </Link>
                      
                      <hr className="my-2 border-gray-100" />
                      
                      <button
                        onClick={handleLogout}
                        className="w-full flex items-center space-x-3 px-4 py-3 text-red-600 hover:bg-red-50 transition-colors"
                      >
                        <ArrowRightOnRectangleIcon className="h-5 w-5" />
                        <span className="font-medium">Cerrar Sesión</span>
                      </button>
                    </div>
                  </div>
                )}
              </div>
            ) : null}
          </div>

          {/* Botón móvil con animación */}
          <button
            onClick={() => setIsOpen(!isOpen)}
            className="lg:hidden relative group p-2"
            aria-label="Menú"
          >
            <div className="absolute inset-0 bg-gray-100 rounded-lg opacity-0 group-hover:opacity-100 transition-opacity" />
            <div className="relative">
              {isOpen ? (
                <XMarkIcon className="h-6 w-6 text-gray-600 transform rotate-90 transition-transform duration-300" />
              ) : (
                <Bars3Icon className="h-6 w-6 text-gray-600" />
              )}
            </div>
          </button>
        </div>

        {/* Menú móvil mejorado */}
        <div 
          className={`lg:hidden overflow-hidden transition-all duration-500 ease-in-out ${
            isOpen ? 'max-h-96 opacity-100 mt-4' : 'max-h-0 opacity-0'
          }`}
        >
          <div className="bg-white rounded-xl shadow-xl p-2 space-y-1 border border-gray-100">
            {(user ? privateMenuItems : publicMenuItems).map((item) => (
              <Link
                key={item.name}
                to={item.path}
                className={`flex items-center space-x-3 px-4 py-3 rounded-lg transition-all duration-300 ${
                  isActive(item.path)
                    ? 'bg-gradient-to-r from-blue-50 to-purple-50 text-blue-600'
                    : 'text-gray-700 hover:bg-gray-50'
                }`}
                onClick={() => setIsOpen(false)}
              >
                {item.icon && (
                  <item.icon className={`h-5 w-5 ${isActive(item.path) ? 'text-blue-600' : 'text-gray-400'}`} />
                )}
                <span className="font-medium">{item.name}</span>
                {isActive(item.path) && (
                  <span className="ml-auto w-1.5 h-1.5 bg-blue-600 rounded-full" />
                )}
              </Link>
            ))}
            
            {/* Botón Solicitar Cita en móvil (público) */}
            {!user && (
              <>
                <Link
                  to="/solicitar-cita"
                  className="flex items-center space-x-3 px-4 py-3 mt-2 bg-gradient-to-r from-blue-600 to-purple-600 text-white rounded-lg hover:from-blue-700 hover:to-purple-700 transition-all duration-300 transform hover:scale-105"
                  onClick={() => setIsOpen(false)}
                >
                  <CalendarIcon className="h-5 w-5" />
                  <span className="font-medium">Solicitar Cita</span>
                </Link>

                {/* ✅ NUEVO BOTÓN INICIAR SESIÓN EN MÓVIL */}
                <Link
                  to="/login"
                  className="flex items-center space-x-3 px-4 py-3 mt-2 border-2 border-blue-600 text-blue-600 rounded-lg hover:bg-blue-50 transition-all duration-300 transform hover:scale-105"
                  onClick={() => setIsOpen(false)}
                >
                  <UserCircleIcon className="h-5 w-5" />
                  <span className="font-medium">Iniciar Sesión</span>
                </Link>
              </>
            )}
            
            {user && (
              <>
                <hr className="my-2 border-gray-100" />
                
                <Link
                  to="/perfil"
                  className="flex items-center space-x-3 px-4 py-3 rounded-lg text-gray-700 hover:bg-gray-50 transition-colors"
                  onClick={() => setIsOpen(false)}
                >
                  <UserCircleIcon className="h-5 w-5 text-gray-400" />
                  <span className="font-medium">Mi Perfil</span>
                </Link>
                
                <Link
                  to="/notificaciones"
                  className="flex items-center justify-between px-4 py-3 rounded-lg text-gray-700 hover:bg-gray-50 transition-colors"
                  onClick={() => setIsOpen(false)}
                >
                  <div className="flex items-center space-x-3">
                    <BellIcon className="h-5 w-5 text-gray-400" />
                    <span className="font-medium">Notificaciones</span>
                  </div>
                  {notifications > 0 && (
                    <span className="bg-red-500 text-white text-xs px-2 py-1 rounded-full">
                      {notifications}
                    </span>
                  )}
                </Link>
                
                <Link
                  to="/configuracion"
                  className="flex items-center space-x-3 px-4 py-3 rounded-lg text-gray-700 hover:bg-gray-50 transition-colors"
                  onClick={() => setIsOpen(false)}
                >
                  <Cog6ToothIcon className="h-5 w-5 text-gray-400" />
                  <span className="font-medium">Configuración</span>
                </Link>
                
                <button
                  onClick={handleLogout}
                  className="w-full flex items-center space-x-3 px-4 py-3 rounded-lg text-red-600 hover:bg-red-50 transition-colors mt-2"
                >
                  <ArrowRightOnRectangleIcon className="h-5 w-5" />
                  <span className="font-medium">Cerrar Sesión</span>
                </button>
              </>
            )}
          </div>
        </div>
      </div>
    </nav>
  );
};

export default Navbar;