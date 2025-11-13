import React, { useState, useEffect } from 'react';
import axios from 'axios';
import Navbar from './components/Navbar';
import Hero from './components/Hero';
import About from './components/About';
import Skills from './components/Skills';
import Experience from './components/Experience';
import Projects from './components/Projects';
import Contact from './components/Contact';
import './App.css';

const API = process.env.REACT_APP_API_URL || 'http://localhost:5001/api';

function App() {
  const [data, setData] = useState({ profile: null, skills: [], experience: [], projects: [] });

  useEffect(() => {
    Promise.all([
      axios.get(`${API}/profile`),
      axios.get(`${API}/skills`),
      axios.get(`${API}/experience`),
      axios.get(`${API}/projects`)
    ]).then(([p, s, e, pr]) => {
      setData({ profile: p.data, skills: s.data, experience: e.data, projects: pr.data });
    });
  }, []);

  if (!data.profile) return <div className="loading">Loading...</div>;

  return (
    <>
      <Navbar />
      <Hero profile={data.profile} />
      <About profile={data.profile} />
      <Skills skills={data.skills} />
      <Experience experience={data.experience} />
      <Projects projects={data.projects} />
      <Contact />
    </>
  );
}

export default App;
