import React from 'react';
import './About.css';

function About({ profile }) {
  return (
    <section id="about" className="about">
      <div className="container">
        <h2 className="section-title">About Me</h2>
        <div className="about-content">
          <p>{profile.bio}</p>
          <div className="about-details">
            <div className="detail-item">
              <i className="fas fa-map-marker-alt"></i>
              <span>{profile.location}</span>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}

export default About;
