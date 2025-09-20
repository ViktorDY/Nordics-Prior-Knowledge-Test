import './NavBar.css';
import uibLogo2 from '../../assets/images/uib_logo.svg'; 
import React from 'react';

function NavBar({ scrollToResults, scrollToReadMore, scrollToEducationInfo, scrollToTop, scrollToReportsAndApply }) {
  return (
    <nav className='navbar'>
      <div className="uib-logo">
        <a href="https://www.uib.no/en" target="_blank" rel="noopener noreferrer">
          <img src={uibLogo2} alt="Universitetet i Bergen" />
        </a>
      </div>
      <div className='navbar item'>
        <div className='btn' onClick={scrollToTop}> {/* Scroll to top */}
          Home
        </div>
      </div>

      <div className='navbar item'>
        <div className='btn' onClick={scrollToResults}> {/* Scroll to resultater */}
          Test Results
        </div>
      </div>

      <div className='navbar item'>
        <div className='btn' onClick={scrollToReadMore}> {/* Scroll to "Read More" */}
          Test Topics
        </div>
      </div>

      <div className='navbar item'>
        <div className='btn' onClick={scrollToEducationInfo}> {/* Scroll to education */}
          What is taught in school?
        </div>
      </div>

      

      <div className='navbar item'>
        <div className='btn' onClick={scrollToReportsAndApply}> {/* Scroll to Reports & Apply */}
          Reports & Apply
        </div>
      </div>
    </nav>
  );
}

export default NavBar;
