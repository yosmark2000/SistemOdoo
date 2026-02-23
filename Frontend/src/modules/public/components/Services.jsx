const services = [
  {
    title: 'Endodoncia',
    description: 'Tratamiento de conductos especializado',
    icon: '🦷'
  },
  {
    title: 'Cirugía',
    description: 'Procedimientos quirúrgicos avanzados',
    icon: '🔬'
  },
  {
    title: 'Emergencias',
    description: 'Atención inmediata 24/7',
    icon: '🚑'
  },
  {
    title: 'Ortodoncia',
    description: 'Alineación y corrección dental',
    icon: '😁'
  }
];

export default function Services() {
  return (
    <section className="py-20 bg-white">
      <div className="container mx-auto px-4">
        <h2 className="text-4xl font-bold text-center text-gray-900 mb-12">
          Nuestros Servicios
        </h2>
        <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-8">
          {services.map((service, index) => (
            <div key={index} className="text-center p-6 rounded-xl hover:shadow-lg transition">
              <div className="text-5xl mb-4">{service.icon}</div>
              <h3 className="text-xl font-semibold text-gray-900 mb-2">{service.title}</h3>
              <p className="text-gray-600">{service.description}</p>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}