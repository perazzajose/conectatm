import { Link } from 'react-router-dom';
import Hero from './Hero';
import Sobre from './Sobre';
import Icon, { icons } from '../../components/Icon';
import ContactoForm from '../../components/ContactoForm';
import { RAMAS } from '../../data/ramas';
import './Home.css';


export default function Home() {
  return (
    <>
      <Hero />

      <section className="caminos" aria-labelledby="caminos-titulo">
        <div className="section-inner">
          <h2 id="caminos-titulo">¿En qué te ayudo?</h2>
          <ul className="caminos-lista">
            {RAMAS.map(r => (
              <li key={r.id} style={{ '--c': r.color }}>
                <Link to={r.to} className="camino">
                  <span className="camino-icono"><Icon size="28">{r.icon}</Icon></span>
                  <span className="camino-texto">
                    <strong>{r.titulo}</strong>
                    <span>{r.resumen}</span>
                  </span>
                  <span className="camino-flecha"><Icon size="26">{icons.flecha}</Icon></span>
                </Link>
              </li>
            ))}
          </ul>
        </div>
      </section>


      <Sobre />
      <ContactoForm />
    </>
  );
}
