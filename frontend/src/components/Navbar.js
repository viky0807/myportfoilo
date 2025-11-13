import React from 'react';
import './Navbar.css';

function Navbar() {
  const scrollTo = (id) => {
    document.getElementById(id)?.scrollIntoView({ behavior: 'smooth' });
  };

  return (
    <nav className="navbar">
      <div className="container">
        <div className="logo">VB</div>
        <ul className="nav-links">
          <li><a onClick={() => scrollTo('home')}>Home</a></li>
          <li><a onClick={() => scrollTo('about')}>About</a></li>
          <li><a onClick={() => scrollTo('skills')}>Skills</a></li>
          <li><a onClick={() => scrollTo('experience')}>Experience</a></li>
          <li><a onClick={() => scrollTo('projects')}>Projects</a></li>
          <li><a onClick={() => scrollTo('contact')}>Contact</a></li>
        </ul>
      </div>
    </nav>
  );
}

export default Navbar;
