import React from 'react';
import './Footer.css';
import projectLeaderImage from '../../assets/images/project-leader.jpg'; // Importerer bildet

import pdf2024 from '../../assets/pdfs/2024_dynamic_report.pdf'
import pdf2023 from '../../assets/pdfs/2023_dynamic_report.pdf'
import research1 from '../../assets/pdfs/Fundamentals_of_Norwegian_CS1.pdf'
import research2 from '../../assets/pdfs/The_Nordic_Prior_Knowledge_Test_in_Programming__Motivation__Development_and_Preliminary_Results.pdf'

function Footer() {
  return (
    <div className="reports-and-applications-container">
      <div className='apply-section'>
      <h3>
            Are you and your institution interested in participating in this project? <a 
              href="https://skjemaker.app.uib.no/view.php?id=14992461" 
              className="apply-button" 
              target="_blank" 
              rel="noopener noreferrer"
            >
              Apply Now
            </a>
            </h3>
      </div>
    
          
      <div className="reports-and-applications-content">
        <div>
          <h3>Reports</h3>
          
          <ul className="reports-list">
            <li> <a href = {pdf2023} download = 'Report_2023.pdf'>Test year 2023</a></li>
            <li> <a href={pdf2024} download='Report_2024.pdf'>Test year  2024</a></li>
            
          </ul>
        </div>
        <div>
        <h3>Research articles</h3>
          
          <ul className="reports-list">
            <li><a href={research1} download={'Fundamentals_of_Norwegian_CS1.pdf'}>Fundamentals of Norwegian CS1</a></li>
            <li><a href={research2} download='The_Nordic_Prior_Knowledge_Test_in_Programming__Motivation__Development_and_Preliminary_Results.pdf'>The Nordic Prior Knowledge Test in Programming: Motivation, Development and Preliminary Results</a></li>
            
          </ul>

        </div>
        <div>
        <h3>News articles</h3>
          
          <ul className="reports-list">
            <li> <a 
                    href='https://www.khrono.no/programmering-pa-videregaende-ga-nye-studenter-et-klart-forsprang/837828' 
                    target="_blank" 
                    rel="noopener noreferrer">
                    Programmering på videre­gående ga nye studenter et klart forsprang</a></li>
            <li> <a 
                    href='https://skolemagasinet.no/pressemelding/ny-laereplan-forer-til-sprik-blant-nye-realfagsstudenter/'
                    target="_blank" 
                    rel="noopener noreferrer">
                    Ny læreplan fører til sprik blant nye realfagsstudenter</a></li>
            <li> <a href='https://www.radionordkapp.no/pressemelding/ny-laereplan-forer-til-sprik-blant-nye-realfagsstudenter/'
                    target="_blank" 
                    rel="noopener noreferrer">
                    Ny læreplan fører til sprik blant nye realfagsstudenter</a></li>
           
          </ul>

        </div>
        </div>
      
            
           
          
        <div className="project-manager-section">
          <h3>Project Manager</h3>
          <div className="project-manager-info">
            <img 
              src={projectLeaderImage} 
              alt="Project Leader" 
              className="project-manager-image" 
            />
            <div className="project-manager-details">
              <p>
                If you have any questions or need further information, feel free to contact the project manager:
              </p>
              <p>
                <strong>Project Manager:</strong> Sondre Bolland<br />
                <strong>Email:</strong> <a href="mailto:sondre.bolland@uib.no">sondre.bolland@uib.no</a><br />
                <strong>Phone:</strong> +47 469 64 520
              </p>
            </div>
          </div>
        </div>
      
      
    </div>
  );
}

export default Footer;
