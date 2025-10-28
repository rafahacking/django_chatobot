import React, { useState } from 'react';
import './App.css';
import Navigation from './components/Navigation';
import Home from './components/Home';
import Contact from './components/Contact';
import Support from './components/Support';
import ChatBot from './components/ChatBot';

function App() {
  const [currentPage, setCurrentPage] = useState('home');

  return (
    <div className="min-h-screen">
      <Navigation currentPage={currentPage} setCurrentPage={setCurrentPage} />
      
      <div className="container mx-auto px-4 py-8 max-w-7xl">
        <div className="glass-card p-8 md:p-12 animate-fade-in">
          {currentPage === 'home' && <Home />}
          {currentPage === 'contact' && <Contact />}
          {currentPage === 'support' && <Support />}
        </div>
      </div>

      <ChatBot setCurrentPage={setCurrentPage} />
    </div>
  );
}

export default App;