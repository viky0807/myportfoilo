import React from 'react';
import './Skills.css';

function Skills({ skills }) {
  const categories = [...new Set(skills.map(s => s.category))];

  return (
    <section id="skills" className="skills">
      <div className="container">
        <h2 className="section-title">Technical Skills</h2>
        <div className="skills-grid">
          {categories.map(cat => (
            <div key={cat} className="skill-category">
              <h3>{cat}</h3>
              <div className="skill-tags">
                {skills.filter(s => s.category === cat).map(skill => (
                  <span key={skill.id} className="tag">{skill.name}</span>
                ))}
              </div>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}

export default Skills;
