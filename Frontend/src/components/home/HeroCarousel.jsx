import React, { useState, useEffect, useCallback } from 'react';
import { Link } from 'react-router-dom';
import { 
  ChevronLeftIcon, 
  ChevronRightIcon,
  PlayIcon,
  PauseIcon
} from '@heroicons/react/24/outline';

const slides = [
  {
    id: 1,
    image: 'https://images.unsplash.com/photo-1629909613654-3e3643f4b5d2?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=2069&q=80',
    title: 'Bienvenido a Nuestra Clínica Dental',
    subtitle: 'Cuidamos tu sonrisa con la mejor tecnología',
    buttonText: 'Solicitar Cita',
    buttonLink: '/solicitar-cita',
    color: '#4F46E5',
    gradient: 'from-blue-600 to-purple-600'
  },
  {
    id: 2,
    image: 'https://images.unsplash.com/photo-1579684385127-1ef15d508118?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=2080&q=80',
    title: 'Tecnología de Punta',
    subtitle: 'Equipos modernos para tu diagnóstico y tratamiento',
    buttonText: 'Conocer Más',
    buttonLink: '/servicios',
    color: '#059669',
    gradient: 'from-green-500 to-teal-500'
  },
  {
    id: 3,
    image: 'https://images.unsplash.com/photo-1606811971618-4486d14e3b99?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=2070&q=80',
    title: 'Equipo Profesional',
    subtitle: 'Especialistas comprometidos con tu salud dental',
    buttonText: 'Conoce al Equipo',
    buttonLink: '/nosotros',
    color: '#7C3AED',
    gradient: 'from-purple-500 to-pink-500'
  }
];

const HeroCarousel = () => {
  const [currentSlide, setCurrentSlide] = useState(0);
  const [isAutoPlaying, setIsAutoPlaying] = useState(true);
  const [isTransitioning, setIsTransitioning] = useState(false);
  const [mousePosition, setMousePosition] = useState({ x: 0, y: 0 });

  const nextSlide = useCallback(() => {
    if (!isTransitioning) {
      setIsTransitioning(true);
      setCurrentSlide((prev) => (prev === slides.length - 1 ? 0 : prev + 1));
      setTimeout(() => setIsTransitioning(false), 700);
    }
  }, [isTransitioning]);

  const prevSlide = useCallback(() => {
    if (!isTransitioning) {
      setIsTransitioning(true);
      setCurrentSlide((prev) => (prev === 0 ? slides.length - 1 : prev - 1));
      setTimeout(() => setIsTransitioning(false), 700);
    }
  }, [isTransitioning]);

  useEffect(() => {
    let timer;
    if (isAutoPlaying) {
      timer = setInterval(() => {
        nextSlide();
      }, 5000);
    }
    return () => clearInterval(timer);
  }, [isAutoPlaying, nextSlide]);

  const handleMouseMove = (e) => {
    const { left, top, width, height } = e.currentTarget.getBoundingClientRect();
    const x = ((e.clientX - left) / width) * 100;
    const y = ((e.clientY - top) / height) * 100;
    setMousePosition({ x, y });
  };

  return (
    <div 
      className="relative h-screen w-full overflow-hidden bg-black"
      onMouseMove={handleMouseMove}
      onMouseEnter={() => setIsAutoPlaying(false)}
      onMouseLeave={() => setIsAutoPlaying(true)}
    >
      {/* Slides con efecto parallax */}
      {slides.map((slide, index) => (
        <div
          key={slide.id}
          className={`absolute inset-0 transition-all duration-1000 ease-out ${
            index === currentSlide 
              ? 'opacity-100 scale-100' 
              : 'opacity-0 scale-110 pointer-events-none'
          }`}
        >
          {/* Imagen de fondo con efecto parallax */}
          <div 
            className="absolute inset-0 transition-transform duration-7000"
            style={{
              transform: `scale(1.1) translate(${(mousePosition.x - 50) * 0.02}px, ${(mousePosition.y - 50) * 0.02}px)`,
              transition: 'transform 3s ease-out'
            }}
          >
            <img
              src={slide.image}
              alt={slide.title}
              className="w-full h-full object-cover"
            />
          </div>

          {/* Overlay con gradiente múltiple */}
          <div className="absolute inset-0 bg-gradient-to-t from-black/80 via-black/40 to-transparent" />
          <div 
            className="absolute inset-0"
            style={{
              background: `radial-gradient(circle at ${mousePosition.x}% ${mousePosition.y}%, transparent 0%, rgba(0,0,0,0.4) 100%)`
            }}
          />

          {/* Contenido animado */}
          <div className="absolute inset-0 flex flex-col items-center justify-center text-center text-white px-4">
            <div
              className={`transform transition-all duration-1000 delay-300 ${
                index === currentSlide 
                  ? 'translate-y-0 opacity-100' 
                  : 'translate-y-10 opacity-0'
              }`}
            >
              {/* Badge animado */}
              <div className="mb-6 inline-block">
                <div className="relative">
                  <div className="absolute inset-0 bg-white/20 rounded-full blur-xl animate-pulse" />
                  <span 
                    className="relative px-6 py-2 rounded-full text-sm font-semibold"
                    style={{
                      background: `linear-gradient(135deg, ${slide.color}20 0%, ${slide.color}40 100%)`,
                      border: `1px solid ${slide.color}60`,
                      color: 'white'
                    }}
                  >
                    ✦  Excelencia Dental  ✦
                  </span>
                </div>
              </div>

              {/* Título con animación de letras */}
              <h1 className="mb-4 text-5xl md:text-7xl lg:text-8xl font-black">
                {slide.title.split(' ').map((word, i) => (
                  <span
                    key={i}
                    className="inline-block mx-2"
                    style={{
                      animation: `floatWord 0.5s ease-out ${i * 0.1}s`
                    }}
                  >
                    {word}
                  </span>
                ))}
              </h1>

              {/* Subtítulo con gradiente */}
              <p className="mb-8 text-xl md:text-2xl lg:text-3xl text-white/90 max-w-3xl mx-auto">
                {slide.subtitle}
              </p>

              {/* Botón con efecto 3D */}
              <Link
                to={slide.buttonLink}
                className="group relative inline-block"
              >
                <div className="absolute inset-0 bg-white rounded-full blur-xl opacity-50 group-hover:opacity-75 transition-opacity" />
                <div 
                  className={`relative bg-gradient-to-r ${slide.gradient} text-white px-10 py-4 rounded-full text-lg font-semibold transform transition-all duration-300 hover:scale-110 hover:rotate-1 hover:shadow-2xl`}
                >
                  <span className="relative z-10 flex items-center space-x-2">
                    <span>{slide.buttonText}</span>
                    <svg 
                      className="w-5 h-5 group-hover:translate-x-1 transition-transform" 
                      fill="none" 
                      stroke="currentColor" 
                      viewBox="0 0 24 24"
                    >
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M17 8l4 4m0 0l-4 4m4-4H3" />
                    </svg>
                  </span>
                </div>
              </Link>
            </div>
          </div>
        </div>
      ))}

      {/* Controles de navegación con efectos */}
      <button 
        onClick={prevSlide}
        className="absolute left-4 top-1/2 -translate-y-1/2 group"
        disabled={isTransitioning}
      >
        <div className="relative">
          <div className="absolute inset-0 bg-white/30 rounded-full blur-xl opacity-0 group-hover:opacity-100 transition-opacity" />
          <div className="relative bg-white/20 hover:bg-white/30 backdrop-blur-md p-4 rounded-full text-white transition-all duration-300 hover:scale-110 border border-white/30">
            <ChevronLeftIcon className="h-6 w-6" />
          </div>
        </div>
      </button>

      <button 
        onClick={nextSlide}
        className="absolute right-4 top-1/2 -translate-y-1/2 group"
        disabled={isTransitioning}
      >
        <div className="relative">
          <div className="absolute inset-0 bg-white/30 rounded-full blur-xl opacity-0 group-hover:opacity-100 transition-opacity" />
          <div className="relative bg-white/20 hover:bg-white/30 backdrop-blur-md p-4 rounded-full text-white transition-all duration-300 hover:scale-110 border border-white/30">
            <ChevronRightIcon className="h-6 w-6" />
          </div>
        </div>
      </button>

      {/* Indicadores con animación */}
      <div className="absolute bottom-8 left-1/2 -translate-x-1/2 flex items-center space-x-3">
        {slides.map((slide, index) => (
          <button
            key={index}
            onClick={() => !isTransitioning && setCurrentSlide(index)}
            className="group relative"
          >
            <div 
              className={`h-2 rounded-full transition-all duration-500 ${
                index === currentSlide ? 'w-12 bg-white' : 'w-2 bg-white/50 hover:bg-white/75'
              }`}
            />
            {index === currentSlide && (
              <div 
                className="absolute inset-0 h-2 rounded-full bg-white/30"
                style={{
                  animation: 'pulseWidth 5s linear infinite'
                }}
              />
            )}
          </button>
        ))}

        {/* Control de reproducción automática */}
        <button
          onClick={() => setIsAutoPlaying(!isAutoPlaying)}
          className="ml-4 bg-white/20 hover:bg-white/30 backdrop-blur-md p-2 rounded-full transition-all"
        >
          {isAutoPlaying ? (
            <PauseIcon className="h-4 w-4 text-white" />
          ) : (
            <PlayIcon className="h-4 w-4 text-white" />
          )}
        </button>
      </div>

      {/* Contador de slides */}
      <div className="absolute top-8 right-8 bg-white/10 backdrop-blur-md px-4 py-2 rounded-full text-white text-sm font-mono border border-white/20">
        {String(currentSlide + 1).padStart(2, '0')} / {String(slides.length).padStart(2, '0')}
      </div>

      {/* Estilos personalizados */}
      <style type="text/css">{`
        @keyframes floatWord {
          0% {
            opacity: 0;
            transform: translateY(50px);
          }
          100% {
            opacity: 1;
            transform: translateY(0);
          }
        }
        
        @keyframes pulseWidth {
          0% {
            width: 0;
            opacity: 0.5;
          }
          50% {
            width: 100%;
            opacity: 0.8;
          }
          100% {
            width: 0;
            opacity: 0.5;
          }
        }
        
        @keyframes float {
          0%, 100% {
            transform: translateY(0px);
          }
          50% {
            transform: translateY(-10px);
          }
        }
        
        .animate-float {
          animation: float 3s ease-in-out infinite;
        }
        
        .transition-all {
          transition-property: all;
          transition-timing-function: cubic-bezier(0.4, 0, 0.2, 1);
        }
        
        .duration-7000 {
          transition-duration: 7000ms;
        }
      `}</style>
    </div>
  );
};

export default HeroCarousel;