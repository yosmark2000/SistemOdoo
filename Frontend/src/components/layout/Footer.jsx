import React from 'react';
import { Link } from 'react-router-dom';
import { 
  PhoneIcon, 
  EnvelopeIcon, 
  MapPinIcon,
  ClockIcon,
  HeartIcon,
  ShieldCheckIcon
} from '@heroicons/react/24/outline';

const Footer = () => {
  const currentYear = new Date().getFullYear();

  const quickLinks = [
    { name: 'Inicio', path: '/' },
    { name: 'Servicios', path: '/servicios' },
    { name: 'Nosotros', path: '/nosotros' },
    { name: 'Contacto', path: '/contacto' },
    { name: 'Blog', path: '/blog' },
    { name: 'FAQ', path: '/faq' }
  ];

  const services = [
    { name: 'Limpieza Dental', path: '/servicios/limpieza' },
    { name: 'Blanqueamiento', path: '/servicios/blanqueamiento' },
    { name: 'Ortodoncia', path: '/servicios/ortodoncia' },
    { name: 'Implantes', path: '/servicios/implantes' },
    { name: 'Endodoncia', path: '/servicios/endodoncia' },
    { name: 'Cirugía Oral', path: '/servicios/cirugia' }
  ];

  const contactInfo = [
    { icon: PhoneIcon, text: '+57 (123) 456-7890', link: 'tel:+571234567890' },
    { icon: EnvelopeIcon, text: 'info@dentalcare.com', link: 'mailto:info@dentalcare.com' },
    { icon: MapPinIcon, text: 'Av. Principal #123, Medellín', link: 'https://maps.google.com' },
    { icon: ClockIcon, text: 'Lun-Vie: 9am - 7pm | Sáb: 9am - 2pm' }
  ];

  const socialLinks = [
    { 
      icon: (props) => (
        <svg {...props} viewBox="0 0 24 24" fill="currentColor">
          <path d="M22 12c0-5.523-4.477-10-10-10S2 6.477 2 12c0 4.991 3.657 9.128 8.438 9.879v-6.99h-2.54V12h2.54V9.797c0-2.506 1.492-3.89 3.777-3.89 1.094 0 2.238.195 2.238.195v2.46h-1.26c-1.243 0-1.63.771-1.63 1.562V12h2.773l-.443 2.89h-2.33v6.99C18.343 21.128 22 16.991 22 12z"/>
        </svg>
      ),
      link: 'https://facebook.com',
      name: 'Facebook'
    },
    { 
      icon: (props) => (
        <svg {...props} viewBox="0 0 24 24" fill="currentColor">
          <path d="M8.29 20.251c7.547 0 11.675-6.253 11.675-11.675 0-.178 0-.355-.012-.53A8.348 8.348 0 0022 5.92a8.19 8.19 0 01-2.357.646 4.118 4.118 0 001.804-2.27 8.224 8.224 0 01-2.605.996 4.107 4.107 0 00-6.993 3.743 11.65 11.65 0 01-8.457-4.287 4.106 4.106 0 001.27 5.477A4.072 4.072 0 012.8 9.713v.052a4.105 4.105 0 003.292 4.022 4.095 4.095 0 01-1.853.07 4.108 4.108 0 003.834 2.85A8.233 8.233 0 012 18.407a11.616 11.616 0 006.29 1.84"/>
        </svg>
      ),
      link: 'https://twitter.com',
      name: 'Twitter'
    },
    { 
      icon: (props) => (
        <svg {...props} viewBox="0 0 24 24" fill="currentColor">
          <path d="M12.315 2c2.43 0 2.784.013 3.808.06 1.064.049 1.791.218 2.427.465.686.256 1.267.574 1.788.996.52.422.93.944 1.226 1.548.269.586.434 1.212.496 1.862.052.648.07 1.022.073 3.254v.944c-.003 2.231-.021 2.606-.073 3.254-.062.65-.227 1.276-.496 1.862-.296.604-.706 1.126-1.226 1.548-.52.422-1.102.74-1.788.996-.636.247-1.363.416-2.427.465-1.024.047-1.379.06-3.808.06-2.43 0-2.784-.013-3.808-.06-1.064-.049-1.791-.218-2.427-.465a4.874 4.874 0 01-1.788-.996 4.581 4.581 0 01-1.226-1.548 4.326 4.326 0 01-.496-1.862c-.052-.648-.07-1.022-.073-3.254v-.944c.003-2.231.021-2.606.073-3.254.062-.65.227-1.276.496-1.862.296-.604.706-1.126 1.226-1.548.52-.422 1.102-.74 1.788-.996.636-.247 1.363-.416 2.427-.465 1.024-.047 1.379-.06 3.808-.06zM12 6.865a5.135 5.135 0 100 10.27 5.135 5.135 0 000-10.27zm0 1.802a3.333 3.333 0 110 6.666 3.333 3.333 0 010-6.666zm5.338-3.205a1.2 1.2 0 110 2.4 1.2 1.2 0 010-2.4z"/>
        </svg>
      ),
      link: 'https://instagram.com',
      name: 'Instagram'
    }
  ];

  return (
    <footer className="relative bg-gradient-to-b from-gray-900 to-gray-950 text-white pt-16 pb-8 overflow-hidden">
      {/* Fondo decorativo */}
      <div className="absolute inset-0 overflow-hidden">
        <div className="absolute -top-40 -right-40 w-80 h-80 bg-blue-500/10 rounded-full blur-3xl animate-pulse" />
        <div className="absolute -bottom-40 -left-40 w-80 h-80 bg-purple-500/10 rounded-full blur-3xl animate-pulse delay-1000" />
      </div>

      {/* Línea superior decorativa */}
      <div className="absolute top-0 left-0 right-0 h-1 bg-gradient-to-r from-blue-500 via-purple-500 to-pink-500" />

      <div className="container mx-auto px-4 relative">
        {/* Logo y descripción principal */}
        <div className="text-center mb-12">
          <Link to="/" className="inline-block mb-4">
            <h2 className="text-4xl font-bold bg-gradient-to-r from-blue-400 to-purple-400 bg-clip-text text-transparent">
              DentalCare
            </h2>
          </Link>
          <p className="text-gray-400 max-w-2xl mx-auto">
            Transformamos sonrisas con tecnología de punta y el mejor equipo humano. 
            Más de 15 años devolviendo confianza a nuestros pacientes.
          </p>
        </div>

        {/* Grid principal - 4 columnas */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8 mb-12">
          {/* Columna 1 - Contacto */}
          <div className="space-y-4">
            <h3 className="text-lg font-semibold mb-4 text-white/90 border-b border-white/10 pb-2">
              Contacto
            </h3>
            <ul className="space-y-3">
              {contactInfo.map((item, index) => (
                <li key={index}>
                  {item.link ? (
                    <a
                      href={item.link}
                      className="flex items-start space-x-3 text-gray-400 hover:text-white transition-colors group"
                      target={item.link.startsWith('http') ? '_blank' : undefined}
                      rel="noopener noreferrer"
                    >
                      <item.icon className="h-5 w-5 text-gray-500 group-hover:text-blue-400 transition-colors flex-shrink-0 mt-0.5" />
                      <span className="text-sm">{item.text}</span>
                    </a>
                  ) : (
                    <div className="flex items-start space-x-3 text-gray-400">
                      <item.icon className="h-5 w-5 text-gray-500 flex-shrink-0 mt-0.5" />
                      <span className="text-sm">{item.text}</span>
                    </div>
                  )}
                </li>
              ))}
            </ul>
          </div>

          {/* Columna 2 - Enlaces Rápidos */}
          <div>
            <h3 className="text-lg font-semibold mb-4 text-white/90 border-b border-white/10 pb-2">
              Enlaces Rápidos
            </h3>
            <ul className="space-y-2">
              {quickLinks.map((link, index) => (
                <li key={index}>
                  <Link
                    to={link.path}
                    className="text-gray-400 hover:text-white transition-colors inline-flex items-center group"
                  >
                    <span className="w-1 h-1 bg-blue-500 rounded-full mr-2 group-hover:scale-150 transition-transform" />
                    {link.name}
                  </Link>
                </li>
              ))}
            </ul>
          </div>

          {/* Columna 3 - Servicios */}
          <div>
            <h3 className="text-lg font-semibold mb-4 text-white/90 border-b border-white/10 pb-2">
              Servicios
            </h3>
            <ul className="space-y-2">
              {services.map((service, index) => (
                <li key={index}>
                  <Link
                    to={service.path}
                    className="text-gray-400 hover:text-white transition-colors inline-flex items-center group"
                  >
                    <span className="w-1 h-1 bg-purple-500 rounded-full mr-2 group-hover:scale-150 transition-transform" />
                    {service.name}
                  </Link>
                </li>
              ))}
            </ul>
          </div>

          {/* Columna 4 - Redes Sociales y Certificaciones */}
          <div>
            <h3 className="text-lg font-semibold mb-4 text-white/90 border-b border-white/10 pb-2">
              Síguenos
            </h3>
            
            {/* Redes Sociales */}
            <div className="flex space-x-3 mb-6">
              {socialLinks.map((social, index) => (
                <a
                  key={index}
                  href={social.link}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="group"
                  aria-label={social.name}
                >
                  <div className="w-10 h-10 bg-white/5 rounded-lg flex items-center justify-center hover:bg-white/10 transition-all transform hover:scale-110 hover:rotate-6">
                    <social.icon className="h-5 w-5 text-gray-400 group-hover:text-white" />
                  </div>
                </a>
              ))}
            </div>

            {/* Certificaciones */}
            <div className="space-y-2">
              <div className="flex items-center space-x-2 text-sm text-gray-400">
                <ShieldCheckIcon className="h-4 w-4 text-green-400" />
                <span>Certificación ISO 9001</span>
              </div>
              <div className="flex items-center space-x-2 text-sm text-gray-400">
                <HeartIcon className="h-4 w-4 text-red-400" />
                <span>Clínica Libre de Humo</span>
              </div>
            </div>
          </div>
        </div>

        {/* Línea divisoria */}
        <div className="border-t border-white/10 my-8" />

        {/* Copyright y términos */}
        <div className="flex flex-col md:flex-row justify-between items-center text-sm text-gray-400">
          <div className="flex flex-col md:flex-row items-center space-y-2 md:space-y-0 md:space-x-4 mb-4 md:mb-0">
            <span>&copy; {currentYear} DentalCare. Todos los derechos reservados.</span>
            <span className="hidden md:inline text-white/20">|</span>
            <div className="flex space-x-4">
              <Link to="/privacidad" className="hover:text-white transition-colors">Privacidad</Link>
              <Link to="/terminos" className="hover:text-white transition-colors">Términos</Link>
              <Link to="/cookies" className="hover:text-white transition-colors">Cookies</Link>
            </div>
          </div>
          
          {/* Métodos de pago */}
          <div className="flex items-center space-x-2">
            <span className="text-xs text-gray-500">Aceptamos:</span>
            <div className="flex space-x-1">
              <div className="px-2 py-1 bg-white/5 rounded text-xs">VISA</div>
              <div className="px-2 py-1 bg-white/5 rounded text-xs">MC</div>
              <div className="px-2 py-1 bg-white/5 rounded text-xs">AMEX</div>
            </div>
          </div>
        </div>
      </div>
    </footer>
  );
};

export default Footer;