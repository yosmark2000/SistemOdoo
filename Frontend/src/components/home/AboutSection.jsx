import React, { useState, useEffect, useRef } from 'react';
import { Link } from 'react-router-dom';
import { 
  UserGroupIcon, 
  ClockIcon, 
  CurrencyDollarIcon,
  CheckBadgeIcon,
  ShieldCheckIcon,
  HeartIcon,
  SparklesIcon
} from '@heroicons/react/24/outline';

const AboutSection = () => {
  const [isVisible, setIsVisible] = useState(false);
  const [activeStat, setActiveStat] = useState(null);
  const sectionRef = useRef(null);
  const [counts, setCounts] = useState({
    patients: 0,
    years: 0,
    treatments: 0
  });

  const stats = [
    { 
      id: 1, 
      name: 'Pacientes Atendidos', 
      value: 15000, 
      display: '15,000+', 
      icon: UserGroupIcon,
      color: '#4F46E5',
      lightColor: '#EEF2FF',
      suffix: '+'
    },
    { 
      id: 2, 
      name: 'Años de Experiencia', 
      value: 15, 
      display: '15+', 
      icon: ClockIcon,
      color: '#059669',
      lightColor: '#D1FAE5',
      suffix: '+'
    },
    { 
      id: 3, 
      name: 'Tratamientos Exitosos', 
      value: 25000, 
      display: '25,000+', 
      icon: CurrencyDollarIcon,
      color: '#7C3AED',
      lightColor: '#F3E8FF',
      suffix: '+'
    }
  ];

  const features = [
    { 
      icon: ShieldCheckIcon, 
      title: 'Máxima Seguridad', 
      description: 'Protocolos de bioseguridad y esterilización avanzada',
      color: '#4F46E5'
    },
    { 
      icon: HeartIcon, 
      title: 'Atención Personalizada', 
      description: 'Tratamientos adaptados a tus necesidades',
      color: '#059669'
    },
    { 
      icon: SparklesIcon, 
      title: 'Tecnología de Punta', 
      description: 'Equipos de última generación para tu diagnóstico',
      color: '#7C3AED'
    }
  ];

  useEffect(() => {
    const observer = new IntersectionObserver(
      ([entry]) => {
        if (entry.isIntersecting) {
          setIsVisible(true);
        }
      },
      { threshold: 0.3 }
    );

    if (sectionRef.current) {
      observer.observe(sectionRef.current);
    }

    return () => observer.disconnect();
  }, []);

  useEffect(() => {
    if (isVisible) {
      const interval = setInterval(() => {
        setCounts(prev => ({
          patients: Math.min(prev.patients + 150, stats[0].value),
          years: Math.min(prev.years + 1, stats[1].value),
          treatments: Math.min(prev.treatments + 250, stats[2].value)
        }));
      }, 20);

      return () => clearInterval(interval);
    }
  }, [isVisible]);

  return (
    <section 
      ref={sectionRef}
      className="py-20 bg-gradient-to-b from-white via-gray-50 to-white overflow-hidden"
    >
      {/* Fondo decorativo */}
      <div className="absolute inset-0 overflow-hidden">
        <div className="absolute top-0 left-0 w-full h-full">
          {/* Círculos decorativos */}
          <div 
            className="absolute top-20 left-20 w-64 h-64 rounded-full"
            style={{
              background: 'radial-gradient(circle, rgba(79,70,229,0.1) 0%, transparent 70%)',
              filter: 'blur(40px)',
              animation: 'float 8s ease-in-out infinite'
            }}
          />
          <div 
            className="absolute bottom-20 right-20 w-96 h-96 rounded-full"
            style={{
              background: 'radial-gradient(circle, rgba(5,150,105,0.1) 0%, transparent 70%)',
              filter: 'blur(60px)',
              animation: 'float 12s ease-in-out infinite reverse'
            }}
          />
          <div 
            className="absolute top-1/2 left-1/2 transform -translate-x-1/2 -translate-y-1/2 w-96 h-96 rounded-full"
            style={{
              background: 'radial-gradient(circle, rgba(124,58,237,0.05) 0%, transparent 70%)',
              filter: 'blur(60px)',
              animation: 'pulse 8s ease-in-out infinite'
            }}
          />
        </div>
      </div>

      <div className="container mx-auto px-4 relative">
        <div className="flex flex-col lg:flex-row items-center gap-16">
          {/* Columna izquierda - Imagen con efectos */}
          <div className="lg:w-1/2 relative">
            {/* Marco decorativo */}
            <div 
              className={`absolute -top-4 -left-4 w-full h-full rounded-2xl transition-all duration-1000 ${
                isVisible ? 'translate-x-4 translate-y-4 opacity-100' : 'translate-x-0 translate-y-0 opacity-0'
              }`}
              style={{
                border: '2px solid #4F46E5',
                zIndex: 0
              }}
            />
            
            <div 
              className={`relative z-10 transition-all duration-1000 ${
                isVisible ? 'translate-x-0 translate-y-0 opacity-100' : 'translate-x-10 translate-y-10 opacity-0'
              }`}
            >
              <img
                src="https://images.unsplash.com/photo-1629909615184-73f481c6c38e?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=2069&q=80"
                alt="Clínica Dental"
                className="rounded-2xl shadow-2xl relative z-10 transform hover:scale-105 transition-transform duration-700"
              />
              
              {/* Badge flotante */}
              <div 
                className="absolute -bottom-6 -right-6 bg-white rounded-2xl shadow-xl p-4 transform hover:scale-110 transition-all duration-300 cursor-pointer"
                style={{
                  borderLeft: `4px solid #4F46E5`,
                  animation: 'float 3s ease-in-out infinite'
                }}
              >
                <div className="flex items-center space-x-3">
                  <CheckBadgeIcon className="h-8 w-8 text-blue-600" />
                  <div>
                    <p className="text-xs text-gray-500">Certificación</p>
                    <p className="font-bold text-gray-900">ISO 9001:2024</p>
                  </div>
                </div>
              </div>
            </div>

            {/* Estadísticas flotantes */}
            <div 
              className={`absolute -left-12 top-1/2 transform -translate-y-1/2 bg-white rounded-xl shadow-xl p-4 transition-all duration-1000 delay-500 ${
                isVisible ? 'opacity-100 translate-x-0' : 'opacity-0 -translate-x-10'
              }`}
            >
              <div className="flex items-center space-x-3">
                <div className="w-10 h-10 bg-green-100 rounded-lg flex items-center justify-center">
                  <HeartIcon className="h-6 w-6 text-green-600" />
                </div>
                <div>
                  <p className="text-xs text-gray-500">Satisfacción</p>
                  <p className="font-bold text-gray-900">99.8%</p>
                </div>
              </div>
            </div>
          </div>

          {/* Columna derecha - Contenido */}
          <div className="lg:w-1/2 space-y-8">
            {/* Etiqueta */}
            <div 
              className={`inline-block px-6 py-2 rounded-full transition-all duration-1000 delay-200 ${
                isVisible ? 'opacity-100 translate-y-0' : 'opacity-0 translate-y-10'
              }`}
              style={{
                background: 'linear-gradient(135deg, #EEF2FF 0%, #FFFFFF 100%)',
                border: '1px solid rgba(79, 70, 229, 0.2)'
              }}
            >
              <span className="text-sm font-semibold" style={{ color: '#4F46E5' }}>
                ✦  Quiénes Somos  ✦
              </span>
            </div>

            {/* Título */}
            <h2 
              className={`text-5xl md:text-6xl font-black transition-all duration-1000 delay-400 ${
                isVisible ? 'opacity-100 translate-y-0' : 'opacity-0 translate-y-10'
              }`}
            >
              <span className="text-gray-900">Sobre </span>
              <span 
                className="bg-gradient-to-r from-blue-600 to-purple-600 bg-clip-text text-transparent"
              >
                Nuestra Clínica
              </span>
            </h2>

            {/* Descripción */}
            <div 
              className={`space-y-4 transition-all duration-1000 delay-600 ${
                isVisible ? 'opacity-100 translate-y-0' : 'opacity-0 translate-y-10'
              }`}
            >
              <p className="text-lg text-gray-600 leading-relaxed">
                En nuestra clínica dental, nos dedicamos a proporcionar la mejor atención odontológica 
                con un enfoque humano y profesional. Contamos con tecnología de última generación y 
                un equipo de especialistas altamente calificados.
              </p>
              <p className="text-lg text-gray-600 leading-relaxed">
                Nuestra misión es devolver la sonrisa y la confianza a cada paciente, ofreciendo 
                tratamientos personalizados y de calidad en un ambiente cálido y acogedor.
              </p>
            </div>

            {/* Features */}
            <div 
              className={`grid grid-cols-1 md:grid-cols-3 gap-4 transition-all duration-1000 delay-800 ${
                isVisible ? 'opacity-100 translate-y-0' : 'opacity-0 translate-y-10'
              }`}
            >
              {features.map((feature, index) => (
                <div
                  key={index}
                  className="p-4 bg-white rounded-xl shadow-lg hover:shadow-xl transition-all duration-300 transform hover:-translate-y-1"
                  style={{
                    borderLeft: `3px solid ${feature.color}`
                  }}
                >
                  <feature.icon 
                    className="h-6 w-6 mb-2" 
                    style={{ color: feature.color }} 
                  />
                  <h3 className="font-bold text-gray-900 mb-1">{feature.title}</h3>
                  <p className="text-xs text-gray-500">{feature.description}</p>
                </div>
              ))}
            </div>

            {/* Estadísticas animadas */}
            <div 
              className={`grid grid-cols-3 gap-6 py-8 transition-all duration-1000 delay-1000 ${
                isVisible ? 'opacity-100 translate-y-0' : 'opacity-0 translate-y-10'
              }`}
            >
              {stats.map((stat, index) => (
                <div 
                  key={stat.id}
                  className="text-center relative group"
                  onMouseEnter={() => setActiveStat(stat.id)}
                  onMouseLeave={() => setActiveStat(null)}
                >
                  <div 
                    className={`absolute inset-0 rounded-2xl transition-all duration-300 ${
                      activeStat === stat.id ? 'scale-110' : 'scale-100'
                    }`}
                    style={{
                      background: `radial-gradient(circle at center, ${stat.lightColor} 0%, transparent 70%)`,
                      opacity: activeStat === stat.id ? 0.8 : 0
                    }}
                  />
                  <stat.icon 
                    className={`h-8 w-8 mx-auto mb-2 transition-all duration-300 ${
                      activeStat === stat.id ? 'scale-110' : 'scale-100'
                    }`}
                    style={{ color: stat.color }}
                  />
                  <div className="text-3xl font-bold text-gray-900">
                    {stat.id === 1 ? counts.patients.toLocaleString() : 
                     stat.id === 2 ? counts.years : 
                     counts.treatments.toLocaleString()}
                    {stat.suffix}
                  </div>
                  <div className="text-sm text-gray-500">{stat.name}</div>
                </div>
              ))}
            </div>

            {/* Botón de acción */}
            <div 
              className={`transition-all duration-1000 delay-1200 ${
                isVisible ? 'opacity-100 translate-y-0' : 'opacity-0 translate-y-10'
              }`}
            >
              <Link
                to="/nosotros"
                className="group relative inline-flex items-center space-x-3 bg-gradient-to-r from-blue-600 to-purple-600 text-white px-8 py-4 rounded-xl font-semibold overflow-hidden transform hover:scale-105 transition-all duration-300 shadow-xl hover:shadow-2xl"
              >
                <span className="relative z-10">Conoce nuestra historia</span>
                <svg 
                  className="relative z-10 w-5 h-5 group-hover:translate-x-1 transition-transform" 
                  fill="none" 
                  stroke="currentColor" 
                  viewBox="0 0 24 24"
                >
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M17 8l4 4m0 0l-4 4m4-4H3" />
                </svg>
                <div 
                  className="absolute inset-0 bg-white transform scale-x-0 group-hover:scale-x-100 transition-transform origin-left duration-500"
                  style={{ opacity: 0.2 }}
                />
              </Link>
            </div>
          </div>
        </div>
      </div>

      {/* Estilos CSS personalizados */}
      <style type="text/css">{`
        @keyframes float {
          0%, 100% { transform: translateY(0px); }
          50% { transform: translateY(-20px); }
        }
        
        @keyframes pulse {
          0%, 100% { opacity: 0.5; }
          50% { opacity: 1; }
        }
        
        .animate-float {
          animation: float 6s ease-in-out infinite;
        }
        
        .animate-pulse-slow {
          animation: pulse 4s ease-in-out infinite;
        }
        
        .transition-all {
          transition-property: all;
          transition-timing-function: cubic-bezier(0.4, 0, 0.2, 1);
          transition-duration: 300ms;
        }
        
        .duration-1000 {
          transition-duration: 1000ms;
        }
        
        .delay-200 { transition-delay: 200ms; }
        .delay-400 { transition-delay: 400ms; }
        .delay-600 { transition-delay: 600ms; }
        .delay-800 { transition-delay: 800ms; }
        .delay-1000 { transition-delay: 1000ms; }
        .delay-1200 { transition-delay: 1200ms; }
      `}</style>
    </section>
  );
};

export default AboutSection;