import { Link } from 'react-router-dom';
import Icon, { icons } from '../../components/Icon';
import { waLink } from '../../data/contacto';

export default function Hero() {
  return (
    <section className="hero" aria-labelledby="hero-titulo">
      <img
        src="/hero.webp"
        width="1024"
        height="768"
        alt="Plaza de Durazno: palmeras, buganvilias y la pérgola al final del camino"
        className="hero-foto"
        fetchPriority="high"
      />
      <div className="hero-texto">
        <h1 id="hero-titulo">Tu comercio en internet, sin complicarte.</h1>
        <p>Página web, Google Maps y redes para comercios chicos de Uruguay. Presupuesto cerrado y te responde una persona, no un bot.</p>
        <div className="hero-ctas">
          <a href={waLink('Hola José, tengo un comercio y quiero pedirte un presupuesto')} target="_blank" rel="noopener noreferrer" className="btn btn-whatsapp">
            <Icon size="20">{icons.whatsapp}</Icon> Pedir presupuesto
          </a>
          <Link to="/desarrollo#rapidos" className="btn hero-btn-claro">Ver servicios</Link>
        </div>
      </div>
    </section>
  );
}
