import React, { useState, useEffect, useRef } from 'react';
import { 
  PhoneIcon, 
  EnvelopeIcon, 
  MapPinIcon,
  ClockIcon,
  ChatBubbleLeftRightIcon,
  PaperAirplaneIcon,
  CheckCircleIcon
} from '@heroicons/react/24/outline';

const ContactSection = () => {
  const [isVisible, setIsVisible] = useState(false);
  const [activeCard, setActiveCard] = useState(null);
  const [formData, setFormData] = useState({
    name: '',
    email: '',
    phone: '',
    message: ''
  });
  const [formStatus, setFormStatus] = useState({
    submitted: false,
    success: false,
    message: ''
  });
  const sectionRef = useRef(null);

  const contactInfo = [
    {
      id: 1,
      icon: PhoneIcon,
      title: 'Teléfono',
      content: '(123) 456-7890',
      link: 'tel:+1234567890',
      color: '#4F46E5',
      lightColor: '#EEF2FF',
      description: 'Disponible 24/7 para emergencias'
    },
    {
      id: 2,
      icon: EnvelopeIcon,
      title: 'Email',
      content: 'info@clinicadental.com',
      link: 'mailto:info@clinicadental.com',
      color: '#059669',
      lightColor: '#D1FAE5',
      description: 'Respuesta en menos de 24h'
    },
    {
      id: 3,
      icon: MapPinIcon,
      title: 'Dirección',
      content: 'Av. Principal #123, Ciudad',
      link: 'https://maps.google.com',
      color: '#7C3AED',
      lightColor: '#F3E8FF',
      description: 'Estacionamiento gratuito'
    },
    {
      id: 4,
      icon: ClockIcon,
      title: 'Horario',
      content: 'Lun-Vie: 9am - 7pm, Sáb: 9am - 2pm',
      link: null,
      color: '#DC2626',
      lightColor: '#FEE2E2',
      description: 'Domingos cerrado'
    }
  ];

  useEffect(() => {
    const observer = new IntersectionObserver(
      ([entry]) => {
        if (entry.isIntersecting) {
          setIsVisible(true);
        }
      },
      { threshold: 0.2 }
    );

    if (sectionRef.current) {
      observer.observe(sectionRef.current);
    }

    return () => observer.disconnect();
  }, []);

  const handleInputChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({ ...prev, [name]: value }));
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    setFormStatus({ submitted: true, success: true, message: '¡Mensaje enviado con éxito!' });
    setTimeout(() => {
      setFormStatus({ submitted: false, success: false, message: '' });
      setFormData({ name: '', email: '', phone: '', message: '' });
    }, 3000);
  };

  return (
    <section 
      ref={sectionRef}
      className="py-20 bg-gradient-to-b from-gray-50 via-white to-gray-50 overflow-hidden"
    >
      {/* Fondo decorativo */}
      <div className="absolute inset-0 overflow-hidden">
        <div 
          className="absolute top-0 left-0 w-full h-full opacity-30"
          style={{
            backgroundImage: `
              radial-gradient(circle at 20% 30%, rgba(79,70,229,0.1) 0%, transparent 50%),
              radial-gradient(circle at 80% 70%, rgba(5,150,105,0.1) 0%, transparent 50%),
              radial-gradient(circle at 40% 80%, rgba(124,58,237,0.1) 0%, transparent 50%)
            `
          }}
        />
      </div>

      <div className="container mx-auto px-4 relative">
        {/* Encabezado */}
        <div className="text-center mb-16">
          <div 
            className={`inline-block px-6 py-2 rounded-full mb-4 transition-all duration-1000 ${
              isVisible ? 'opacity-100 translate-y-0' : 'opacity-0 translate-y-10'
            }`}
            style={{
              background: 'linear-gradient(135deg, #EEF2FF 0%, #FFFFFF 100%)',
              border: '1px solid rgba(79, 70, 229, 0.2)'
            }}
          >
            <span className="text-sm font-semibold text-blue-600">
              ✦  Atención al Paciente  ✦
            </span>
          </div>

          <h2 
            className={`text-5xl md:text-6xl font-black mb-4 transition-all duration-1000 delay-200 ${
              isVisible ? 'opacity-100 translate-y-0' : 'opacity-0 translate-y-10'
            }`}
          >
            <span className="text-gray-900">¿Hablamos? </span>
            <span className="bg-gradient-to-r from-blue-600 to-purple-600 bg-clip-text text-transparent">
              Contáctanos
            </span>
          </h2>

          <p 
            className={`text-xl text-gray-600 max-w-2xl mx-auto transition-all duration-1000 delay-400 ${
              isVisible ? 'opacity-100 translate-y-0' : 'opacity-0 translate-y-10'
            }`}
          >
            Estamos aquí para atenderte. Agenda tu cita o resuelve tus dudas
          </p>
        </div>

        {/* Grid de contacto */}
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 mb-16">
          {/* Información de contacto */}
          <div className="space-y-6">
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-6">
              {contactInfo.map((item, index) => (
                <div
                  key={item.id}
                  className={`group relative transition-all duration-1000 ${
                    isVisible ? 'opacity-100 translate-y-0' : 'opacity-0 translate-y-20'
                  }`}
                  style={{ transitionDelay: `${600 + index * 200}ms` }}
                  onMouseEnter={() => setActiveCard(item.id)}
                  onMouseLeave={() => setActiveCard(null)}
                >
                  <div 
                    className="absolute inset-0 bg-white rounded-2xl shadow-lg transition-all duration-300"
                    style={{
                      transform: activeCard === item.id ? 'scale(1.05)' : 'scale(1)',
                      boxShadow: activeCard === item.id ? `0 20px 30px -10px ${item.color}80` : '0 10px 20px -5px rgba(0,0,0,0.1)'
                    }}
                  />
                  
                  <div className="relative p-6">
                    <div 
                      className="w-14 h-14 rounded-xl flex items-center justify-center mb-4 transition-all duration-300 group-hover:scale-110"
                      style={{ backgroundColor: item.lightColor }}
                    >
                      <item.icon className="h-7 w-7" style={{ color: item.color }} />
                    </div>
                    
                    <h3 className="text-lg font-bold text-gray-900 mb-2">
                      {item.title}
                    </h3>
                    
                    {item.link ? (
                      <a
                        href={item.link}
                        className="text-gray-600 hover:text-blue-600 transition-colors block mb-2"
                      >
                        {item.content}
                      </a>
                    ) : (
                      <p className="text-gray-600 mb-2">{item.content}</p>
                    )}
                    
                    <p className="text-sm text-gray-400">{item.description}</p>
                  </div>
                </div>
              ))}
            </div>

            {/* Botones de acción rápida */}
            <div 
              className={`flex flex-wrap gap-4 pt-4 transition-all duration-1000 delay-1400 ${
                isVisible ? 'opacity-100 translate-y-0' : 'opacity-0 translate-y-20'
              }`}
            >
              <a
                href="https://wa.me/1234567890"
                target="_blank"
                rel="noopener noreferrer"
                className="flex-1 group relative overflow-hidden bg-green-500 text-white px-6 py-4 rounded-xl font-semibold text-center transform hover:scale-105 transition-all duration-300"
              >
                <div className="absolute inset-0 bg-white opacity-0 group-hover:opacity-20 transition-opacity" />
                <div className="relative flex items-center justify-center space-x-2">
                  <ChatBubbleLeftRightIcon className="h-5 w-5" />
                  <span>WhatsApp</span>
                </div>
              </a>
              
              <a
                href="https://calendly.com"
                target="_blank"
                rel="noopener noreferrer"
                className="flex-1 group relative overflow-hidden bg-blue-600 text-white px-6 py-4 rounded-xl font-semibold text-center transform hover:scale-105 transition-all duration-300"
              >
                <div className="absolute inset-0 bg-white opacity-0 group-hover:opacity-20 transition-opacity" />
                <div className="relative flex items-center justify-center space-x-2">
                  <ClockIcon className="h-5 w-5" />
                  <span>Agendar cita</span>
                </div>
              </a>
            </div>
          </div>

          {/* Formulario de contacto */}
          <div 
            className={`bg-white rounded-2xl shadow-xl p-8 transition-all duration-1000 delay-800 ${
              isVisible ? 'opacity-100 translate-x-0' : 'opacity-0 translate-x-20'
            }`}
          >
            <h3 className="text-2xl font-bold text-gray-900 mb-6">
              Envíanos un mensaje
            </h3>

            <form onSubmit={handleSubmit} className="space-y-6">
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">
                    Nombre completo
                  </label>
                  <input
                    type="text"
                    name="name"
                    value={formData.name}
                    onChange={handleInputChange}
                    required
                    className="w-full px-4 py-3 border border-gray-300 rounded-xl focus:ring-2 focus:ring-blue-500 focus:border-transparent transition-all"
                    placeholder="Juan Pérez"
                  />
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">
                    Email
                  </label>
                  <input
                    type="email"
                    name="email"
                    value={formData.email}
                    onChange={handleInputChange}
                    required
                    className="w-full px-4 py-3 border border-gray-300 rounded-xl focus:ring-2 focus:ring-blue-500 focus:border-transparent transition-all"
                    placeholder="juan@email.com"
                  />
                </div>
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">
                  Teléfono
                </label>
                <input
                  type="tel"
                  name="phone"
                  value={formData.phone}
                  onChange={handleInputChange}
                  required
                  className="w-full px-4 py-3 border border-gray-300 rounded-xl focus:ring-2 focus:ring-blue-500 focus:border-transparent transition-all"
                  placeholder="(123) 456-7890"
                />
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-2">
                  Mensaje
                </label>
                <textarea
                  name="message"
                  value={formData.message}
                  onChange={handleInputChange}
                  required
                  rows="4"
                  className="w-full px-4 py-3 border border-gray-300 rounded-xl focus:ring-2 focus:ring-blue-500 focus:border-transparent transition-all resize-none"
                  placeholder="¿En qué podemos ayudarte?"
                />
              </div>

              <button
                type="submit"
                disabled={formStatus.submitted}
                className="w-full group relative overflow-hidden bg-gradient-to-r from-blue-600 to-purple-600 text-white px-6 py-4 rounded-xl font-semibold transform hover:scale-105 transition-all duration-300 disabled:opacity-50 disabled:cursor-not-allowed"
              >
                <div className="absolute inset-0 bg-white opacity-0 group-hover:opacity-20 transition-opacity" />
                <div className="relative flex items-center justify-center space-x-2">
                  {formStatus.submitted ? (
                    <>
                      <CheckCircleIcon className="h-5 w-5 animate-pulse" />
                      <span>{formStatus.message}</span>
                    </>
                  ) : (
                    <>
                      <PaperAirplaneIcon className="h-5 w-5 group-hover:rotate-12 transition-transform" />
                      <span>Enviar mensaje</span>
                    </>
                  )}
                </div>
              </button>
            </form>

            {/* Notificación de éxito */}
            {formStatus.success && (
              <div className="absolute bottom-4 right-4 bg-green-100 border border-green-400 text-green-700 px-4 py-3 rounded-lg animate-bounce">
                {formStatus.message}
              </div>
            )}
          </div>
        </div>

        {/* Mapa mejorado */}
        <div 
          className={`relative h-96 rounded-2xl overflow-hidden shadow-2xl transition-all duration-1000 delay-1000 ${
            isVisible ? 'opacity-100 scale-100' : 'opacity-0 scale-95'
          }`}
        >
          {/* Overlay decorativo */}
          <div className="absolute inset-0 bg-gradient-to-t from-black/50 via-transparent to-transparent z-10 pointer-events-none" />
          
          <iframe
            src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3966.521260322283!2d-75.5719904!3d6.2444572!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x8e4428dfb80fad05%3A0x42137cfcc7b53b56!2sMedell%C3%ADn%2C%20Antioquia!5e0!3m2!1ses!2sco!4v1700000000000!5m2!1ses!2sco"
            width="100%"
            height="100%"
            style={{ border: 0, filter: 'grayscale(20%)' }}
            allowFullScreen=""
            loading="lazy"
            referrerPolicy="no-referrer-when-downgrade"
            title="Ubicación de la clínica"
            className="transform hover:scale-105 transition-transform duration-700"
          />

          {/* Badge de dirección */}
          <div className="absolute bottom-6 left-6 z-20 bg-white/90 backdrop-blur-sm rounded-xl p-4 shadow-xl">
            <div className="flex items-center space-x-3">
              <MapPinIcon className="h-6 w-6 text-blue-600" />
              <div>
                <p className="font-bold text-gray-900">Visítanos</p>
                <p className="text-sm text-gray-600">Av. Principal #123, Ciudad</p>
              </div>
            </div>
          </div>

          {/* Botón para abrir en Google Maps */}
          <a
            href="https://maps.google.com"
            target="_blank"
            rel="noopener noreferrer"
            className="absolute bottom-6 right-6 z-20 bg-blue-600 text-white px-4 py-2 rounded-lg hover:bg-blue-700 transition-colors shadow-lg flex items-center space-x-2"
          >
            <span>Cómo llegar</span>
            <svg className="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14" />
            </svg>
          </a>
        </div>
      </div>

      {/* Estilos CSS personalizados */}
      <style type="text/css">{`
        @keyframes float {
          0%, 100% { transform: translateY(0px); }
          50% { transform: translateY(-10px); }
        }
        
        @keyframes pulse {
          0%, 100% { opacity: 1; }
          50% { opacity: 0.5; }
        }
        
        .animate-float {
          animation: float 3s ease-in-out infinite;
        }
        
        .animate-pulse {
          animation: pulse 2s ease-in-out infinite;
        }
        
        .transition-all {
          transition-property: all;
          transition-timing-function: cubic-bezier(0.4, 0, 0.2, 1);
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
        .delay-1400 { transition-delay: 1400ms; }
      `}</style>
    </section>
  );
};

export default ContactSection;