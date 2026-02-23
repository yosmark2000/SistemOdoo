export default function Footer() {
  return (
    <footer className="bg-gray-900 text-white py-12">
      <div className="container mx-auto px-4 text-center">
        <p>&copy; 2026 SistemOdoo - Clínica Odontológica</p>
        <div className="flex justify-center gap-4 mt-4">
          <button className="text-gray-400 hover:text-white">Call</button>
          <button className="text-gray-400 hover:text-white">Text</button>
          <button className="text-gray-400 hover:text-white">Email</button>
        </div>
      </div>
    </footer>
  );
}
