import React from 'react';
import './Hero.css';

function Hero({ profile }) {
  return (
    <section id="home" className="hero">
      <div className="container">
        <div className="hero-content">
          <h1>Hi, I'm <span className="highlight">{profile.name}</span></h1>
          <h2>{profile.title}</h2>
          <p>{profile.bio}</p>
          <div className="cta-buttons">
            <a href="#contact" className="btn btn-primary">Get In Touch</a>
            <a href="/resume.pdf" download className="btn btn-secondary">Download CV</a>
            <a href="#projects" className="btn btn-secondary">View Projects</a>
          </div>
          <div className="social-links">
            <a href={profile.linkedin} target="_blank" rel="noreferrer"><i className="fab fa-linkedin"></i></a>
            <a href={profile.github} target="_blank" rel="noreferrer"><i className="fab fa-github"></i></a>
          </div>
        </div>
      </div>
    </section>
  );
}

export default Hero;
