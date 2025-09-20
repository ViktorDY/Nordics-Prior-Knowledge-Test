import React, { useRef } from 'react';
import EducationInfo from './EducationInfo/EducationInfo'; // education info text
import FilterComponent from './Filterforms/FilterComponent';
import Sponsors from './Sponsors';
import Footer from '../footer/Footer';
import './Main.css';
import TopicComponent from './TopicComponent';

function Main({ resultsRef, readMoreRef, educationInfoRef}) {
  return (
    <main>
      <div className="main">
        <Sponsors />
        <div ref={resultsRef}>
          <FilterComponent />
        </div>
        <div ref={readMoreRef}>
          <TopicComponent />
        </div>
        <div ref={educationInfoRef}>
          <EducationInfo />
        </div>
        {/* Legger til ref for Reports & Apply seksjonen */}
       
      </div>
    </main>
  );
}

export default Main;
