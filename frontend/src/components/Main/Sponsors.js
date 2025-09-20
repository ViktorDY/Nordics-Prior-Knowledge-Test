import './Sponsors.css';
import ntnu from '../../assets/images/logos/ntnu.png';
import nmbu from '../../assets/images/logos/nmbu.png';
import uio from '../../assets/images/logos/uio.png';
import ostfold from '../../assets/images/logos/ostfold.png';
import western from '../../assets/images/logos/western.png';
import uib from '../../assets/images/logos/uib.png';
import uis from '../../assets/images/logos/uis.png';
import lu from '../../assets/images/logos/lu.png';
import kristiania from '../../assets/images/logos/kristiania.png';

const sponsors = [
  { image: ntnu, url: 'https://www.ntnu.edu/' },
  { image: nmbu, url: 'https://www.nmbu.no/en' },
  { image: uio, url: 'https://www.uio.no/english/index.html' },
  { image: ostfold, url: 'https://www.hiof.no' },
  { image: western, url: 'https://www.hvl.no/en/' },
  { image: uib, url: 'https://www.uib.no/en' },
  { image: uis, url: 'https://www.uis.no/en' },
  { image: lu, url: 'https://liu.se/en' },
  { image: kristiania, url: 'https://www.kristiania.no/en/' },
];

function StaticSponsors() {
  return (
    <div className="static-image-container">
      <div className="grid-container">
        {sponsors.map((sponsor, index) => (
          <a key={index} href={sponsor.url} target="_blank" rel="noopener noreferrer">
            <img src={sponsor.image} alt={`Sponsor ${index + 1}`} className="sponsor-image" />
          </a>
        ))}
      </div>
    </div>
  );
}


export default StaticSponsors;
