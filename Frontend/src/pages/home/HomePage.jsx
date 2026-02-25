import React from 'react';
import { Link } from 'react-router-dom';
import HeroCarousel from '../../components/home/HeroCarousel';
import ServicesSection from '../../components/home/ServicesSection';
import AboutSection from '../../components/home/AboutSection';
import ContactSection from '../../components/home/ContactSection';
import Navbar from '../../components/layout/Navbar';
import Footer from '../../components/layout/Footer';

const HomePage = () => {
  return (
    <div className="min-h-screen bg-white">
      <Navbar />
      <HeroCarousel />
      <ServicesSection />
      <AboutSection />
      <ContactSection />
      <Footer />
    </div>
  );
};

export default HomePage;