import React, { useState, useEffect, useRef } from 'react';
import { Container, Row, Col, Button } from 'react-bootstrap';
import 'bootstrap/dist/css/bootstrap.min.css';

const ServicesSection = () => {
  const [activeService, setActiveService] = useState(null);
  const [isVisible, setIsVisible] = useState(false);
  const sectionRef = useRef(null);

  useEffect(() => {
    const observer = new IntersectionObserver(
      ([entry]) => {
        if (entry.isIntersecting) {
          setIsVisible(true);
        }
      },
      { threshold: 0.1 }
    );

    if (sectionRef.current) {
      observer.observe(sectionRef.current);
    }

    return () => observer.disconnect();
  }, []);

  const services = [
    {
      id: 1,
      icon: '🦷',
      title: 'Blanqueamiento Dental',
      description: 'Mejora el color de tus dientes, dándole un saludable tono más claro, sin dañar o crear sensibilidad.',
      longDescription: 'Tecnología láser de última generación. Resultados inmediatos y duraderos. Totalmente indoloro.',
      color: '#4F46E5',
      lightColor: '#EEF2FF',
      gradient: 'linear-gradient(135deg, #4F46E5, #6366F1)',
      features: [
        { icon: '⚡', text: 'Resultados inmediatos' },
        { icon: '🛡️', text: 'Sin sensibilidad' },
        { icon: '⏳', text: 'Duración 2+ años' }
      ],
      price: '$150',
      time: '45 min'
    },
    {
      id: 2,
      icon: '🦷',
      title: 'Ortodoncia',
      description: 'Corrige la postura de tus dientes, te ofrecemos tratamientos menos invasivos y con excelentes resultados.',
      longDescription: 'Sistemas de brackets estéticos e invisalign. Tratamiento personalizado y seguimiento digital.',
      color: '#059669',
      lightColor: '#D1FAE5',
      gradient: 'linear-gradient(135deg, #059669, #10B981)',
      features: [
        { icon: '🔄', text: 'Invisalign disponible' },
        { icon: '📱', text: 'Seguimiento digital' },
        { icon: '⚡', text: 'Resultados rápidos' }
      ],
      price: '$200/mes',
      time: '12-24 meses'
    },
    {
      id: 3,
      icon: '🦷',
      title: 'Rehabilitación Oral',
      description: 'Devolvemos la armonía a tu sonrisa brindándote un diagnóstico y tratamiento adecuado.',
      longDescription: 'Implantes, coronas, puentes y prótesis. Recupera la funcionalidad y estética de tu sonrisa.',
      color: '#7C3AED',
      lightColor: '#F3E8FF',
      gradient: 'linear-gradient(135deg, #7C3AED, #8B5CF6)',
      features: [
        { icon: '🦷', text: 'Implantes dentales' },
        { icon: '👑', text: 'Coronas' },
        { icon: '🔧', text: 'Prótesis' }
      ],
      price: '$300',
      time: '3-6 meses'
    }
  ];

  return (
    <section 
      ref={sectionRef}
      className="py-5 position-relative overflow-hidden"
      style={{
        background: 'linear-gradient(180deg, #ffffff 0%, #f8fafc 100%)'
      }}
    >
      {/* Elementos decorativos animados */}
      <div className="decorative-circles">
        {[...Array(6)].map((_, i) => (
          <div
            key={i}
            className="position-absolute rounded-circle"
            style={{
              width: `${100 + i * 50}px`,
              height: `${100 + i * 50}px`,
              background: `linear-gradient(135deg, ${services[i % 3].lightColor} 0%, transparent 100%)`,
              top: `${Math.random() * 100}%`,
              left: `${Math.random() * 100}%`,
              opacity: 0.1 + (i * 0.02),
              filter: 'blur(40px)',
              transform: `translate(-50%, -50%) scale(${isVisible ? 1 : 0})`,
              transition: `transform 1s ease ${i * 0.2}s`,
              zIndex: 0
            }}
          />
        ))}
      </div>

      <Container className="position-relative" style={{ zIndex: 1 }}>
        {/* Encabezado con animación */}
        <Row className="justify-content-center text-center mb-5">
          <Col lg={8}>
            <div 
              className={`mb-4 transform transition-all duration-1000 ${
                isVisible ? 'translate-y-0 opacity-100' : 'translate-y-10 opacity-0'
              }`}
              style={{ transitionDelay: '0.2s' }}
            >
              <span 
                className="d-inline-block px-4 py-2 rounded-pill fw-semibold"
                style={{
                  background: 'linear-gradient(135deg, #EEF2FF 0%, #FFFFFF 100%)',
                  color: '#4F46E5',
                  border: '1px solid rgba(79, 70, 229, 0.2)',
                  fontSize: '0.9rem',
                  letterSpacing: '0.5px'
                }}
              >
                ✦  Especialidades Odontológicas  ✦
              </span>
            </div>

            <h2 
              className={`display-4 fw-bold mb-3 transition-all duration-1000 ${
                isVisible ? 'translate-y-0 opacity-100' : 'translate-y-10 opacity-0'
              }`}
              style={{ transitionDelay: '0.4s' }}
            >
              El Tratamiento Que
            </h2>
            
            <h2 
              className={`display-4 fw-bold mb-4 transition-all duration-1000 ${
                isVisible ? 'translate-y-0 opacity-100' : 'translate-y-10 opacity-0'
              }`}
              style={{ 
                background: 'linear-gradient(135deg, #4F46E5, #7C3AED)',
                WebkitBackgroundClip: 'text',
                WebkitTextFillColor: 'transparent',
                transitionDelay: '0.6s'
              }}
            >
              Necesitas Está Aquí
            </h2>

            <p 
              className={`lead text-secondary mx-auto transition-all duration-1000 ${
                isVisible ? 'translate-y-0 opacity-100' : 'translate-y-10 opacity-0'
              }`}
              style={{ maxWidth: '600px', transitionDelay: '0.8s' }}
            >
              Tecnología de punta y especialistas certificados para devolverte la mejor sonrisa
            </p>
          </Col>
        </Row>

        {/* Grid de servicios */}
        <Row className="g-4">
          {services.map((service, index) => (
            <Col 
              lg={4} 
              md={6} 
              key={service.id}
              className={`transition-all duration-1000 ${
                isVisible ? 'translate-y-0 opacity-100' : 'translate-y-20 opacity-0'
              }`}
              style={{ transitionDelay: `${1 + index * 0.2}s` }}
            >
              <div 
                className="service-card h-100"
                onMouseEnter={() => setActiveService(service.id)}
                onMouseLeave={() => setActiveService(null)}
                style={{
                  background: 'white',
                  borderRadius: '30px',
                  padding: '2rem',
                  boxShadow: activeService === service.id 
                    ? `0 30px 60px -15px ${service.color}40`
                    : '0 20px 40px -10px rgba(0,0,0,0.1)',
                  transform: activeService === service.id ? 'scale(1.02)' : 'scale(1)',
                  transition: 'all 0.3s cubic-bezier(0.4, 0, 0.2, 1)',
                  border: `1px solid ${service.lightColor}`,
                  position: 'relative',
                  overflow: 'hidden'
                }}
              >
                {/* Fondo decorativo */}
                <div 
                  className="position-absolute"
                  style={{
                    top: '-50%',
                    right: '-50%',
                    width: '200%',
                    height: '200%',
                    background: `radial-gradient(circle at 70% 30%, ${service.lightColor} 0%, transparent 70%)`,
                    opacity: activeService === service.id ? 0.8 : 0.3,
                    transition: 'opacity 0.3s ease',
                    pointerEvents: 'none'
                  }}
                />

                {/* Contenido */}
                <div className="position-relative">
                  {/* Icono animado */}
                  <div 
                    className="mb-4 d-inline-block"
                    style={{
                      fontSize: '4rem',
                      transform: activeService === service.id ? 'scale(1.1) rotate(5deg)' : 'scale(1) rotate(0)',
                      transition: 'transform 0.3s ease',
                      filter: activeService === service.id ? 'drop-shadow(0 10px 20px rgba(0,0,0,0.1))' : 'none'
                    }}
                  >
                    {service.icon}
                  </div>

                  {/* Título */}
                  <h3 
                    className="h3 fw-bold mb-3"
                    style={{ color: service.color }}
                  >
                    {service.title}
                  </h3>

                  {/* Descripción */}
                  <p className="text-secondary mb-4" style={{ lineHeight: '1.6' }}>
                    {service.description}
                  </p>

                  {/* Características */}
                  <div className="mb-4">
                    {service.features.map((feature, i) => (
                      <div 
                        key={i}
                        className="d-flex align-items-center mb-2"
                        style={{
                          opacity: activeService === service.id ? 1 : 0.8,
                          transform: activeService === service.id 
                            ? `translateX(5px)` 
                            : 'translateX(0)',
                          transition: `all 0.3s ease ${i * 0.1}s`
                        }}
                      >
                        <span className="me-2" style={{ fontSize: '1.2rem' }}>
                          {feature.icon}
                        </span>
                        <span className="text-secondary">{feature.text}</span>
                      </div>
                    ))}
                  </div>

                  {/* Precio y duración */}
                  <div className="d-flex justify-content-between align-items-center mb-4">
                    <div>
                      <small className="text-secondary d-block">Desde</small>
                      <strong style={{ color: service.color, fontSize: '1.5rem' }}>
                        {service.price}
                      </strong>
                    </div>
                    <div className="text-end">
                      <small className="text-secondary d-block">Duración</small>
                      <strong className="text-secondary">{service.time}</strong>
                    </div>
                  </div>

                  {/* Botón con efecto */}
                  <Button
                    className="w-100 py-3 border-0 rounded-pill fw-semibold position-relative overflow-hidden"
                    style={{
                      background: service.gradient,
                      color: 'white',
                      transition: 'all 0.3s ease'
                    }}
                    onMouseEnter={(e) => {
                      e.target.style.transform = 'translateY(-2px)';
                      e.target.style.boxShadow = `0 10px 20px -5px ${service.color}`;
                    }}
                    onMouseLeave={(e) => {
                      e.target.style.transform = 'translateY(0)';
                      e.target.style.boxShadow = 'none';
                    }}
                  >
                    <span className="position-relative" style={{ zIndex: 1 }}>
                      Agendar consulta
                    </span>
                    <div 
                      className="position-absolute top-50 start-50 translate-middle rounded-circle"
                      style={{
                        width: '300%',
                        height: '300%',
                        background: 'radial-gradient(circle, rgba(255,255,255,0.3) 0%, transparent 70%)',
                        opacity: 0,
                        transition: 'opacity 0.3s ease'
                      }}
                      onMouseEnter={(e) => e.target.style.opacity = 1}
                      onMouseLeave={(e) => e.target.style.opacity = 0}
                    />
                  </Button>
                </div>
              </div>
            </Col>
          ))}
        </Row>

        {/* Sección de CTA */}
        <Row className="justify-content-center mt-5">
          <Col lg={8}>
            <div 
              className={`text-center p-5 rounded-4 transition-all duration-1000 ${
                isVisible ? 'scale-100 opacity-100' : 'scale-95 opacity-0'
              }`}
              style={{
                background: 'linear-gradient(135deg, #4F46E5 0%, #7C3AED 100%)',
                color: 'white',
                transitionDelay: '2s'
              }}
            >
              <h3 className="h2 fw-bold mb-3">¿Listo para tu consulta?</h3>
              <p className="mb-4 opacity-90">
                Agenda una cita hoy mismo y obtén un 20% de descuento en tu primer tratamiento
              </p>
              <Button
                variant="light"
                size="lg"
                className="px-5 py-3 rounded-pill fw-semibold"
                style={{
                  background: 'white',
                  color: '#4F46E5',
                  border: 'none'
                }}
                onMouseEnter={(e) => {
                  e.target.style.transform = 'scale(1.05)';
                  e.target.style.boxShadow = '0 10px 20px rgba(0,0,0,0.2)';
                }}
                onMouseLeave={(e) => {
                  e.target.style.transform = 'scale(1)';
                  e.target.style.boxShadow = 'none';
                }}
              >
                Solicitar cita ahora →
              </Button>
            </div>
          </Col>
        </Row>
      </Container>

      {/* Estilos CSS personalizados */}
      <style type="text/css">{`
        .service-card {
          cursor: pointer;
          transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        }

        .service-card:hover {
          transform: translateY(-5px) !important;
        }

        @keyframes float {
          0%, 100% { transform: translateY(0px); }
          50% { transform: translateY(-10px); }
        }

        .decorative-circles div {
          animation: float 6s ease-in-out infinite;
          pointer-events: none;
        }

        .decorative-circles div:nth-child(2) { animation-delay: -2s; }
        .decorative-circles div:nth-child(3) { animation-delay: -4s; }
        .decorative-circles div:nth-child(4) { animation-delay: -1s; }
        .decorative-circles div:nth-child(5) { animation-delay: -3s; }
        .decorative-circles div:nth-child(6) { animation-delay: -5s; }

        .translate-y-0 { transform: translateY(0); }
        .translate-y-10 { transform: translateY(10px); }
        .translate-y-20 { transform: translateY(20px); }
        .scale-100 { transform: scale(1); }
        .scale-95 { transform: scale(0.95); }
        .opacity-100 { opacity: 1; }
        .opacity-0 { opacity: 0; }
      `}</style>
    </section>
  );
};

export default ServicesSection;