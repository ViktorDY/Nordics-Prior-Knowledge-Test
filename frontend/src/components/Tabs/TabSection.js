import React, { useState } from 'react';
import './TabSection.css'; // import css file for styling
import ResultsTab from './ResultsTab';
import BackgroundTab from './BackgroundTab';
import ConceptsTab from './ConceptsTab';

function Tabs() {
  const [activeTab, setActiveTab] = useState('results');

  const showTab = (tabName) => {
    setActiveTab(tabName);
  };

  return (
    <div className="container">
      <div className="tab-navigation">
        <button 
          className={`tab-button ${activeTab === 'results' ? 'active' : ''}`} 
          onClick={() => showTab('results')}
        >
          Results
          <span className="tooltip-text">
            <strong>Filter by result:</strong>
            <ul>
              <li>Institution: Select results from specific educational institutions to see how students perform there.</li>
              <li>Year: Filter on the year the students completed high school (the options are 2024, 2023, or before 2023).</li>
              <li>Mathematics subject: Show results based on which math subject the students took at upper secondary school.</li>
              <li>Programming subjects: See results for the students divided by which programming subjects they have had.</li>
            </ul>
          </span>
        </button>
        <button 
          className={`tab-button ${activeTab === 'background' ? 'active' : ''}`} 
          onClick={() => showTab('background')}
        >
          Background
          <span className="tooltip-text">
            <strong>Student background:</strong>
            <ul>
              <li>Here you can look at the background of the students who have taken the test.</li>
              <li>Year: Choose between before 2023, 2023, or 2024 to see when the students completed upper secondary school.</li>
              <li>Maths: See statistics based on the maths subjects the students have taken.</li>
              <li>Programming subjects: See which programming subjects the students have taken.</li>
            </ul>
          </span>
        </button>
        <button 
          className={`tab-button ${activeTab === 'concepts' ? 'active' : ''}`} 
          onClick={() => showTab('concepts')}
        >
          Consept
          <span className="tooltip-text">
            <strong>Filter by concept:</strong>
            <ul>
              <li>Institution: See how different institutions perform.</li>
              <li>Background: Filter based on when the students completed upper secondary education, 2024/2023/before 2023, and on maths and programming subjects they have had.</li>
              <li>Concepts: Percentage value of results can be seen in the radar diagram in the corners.</li>
            </ul>
          </span>
        </button>
      </div>            

      {activeTab === 'results' && <ResultsTab />}
      {activeTab === 'background' && <BackgroundTab />}
      {activeTab === 'concepts' && <ConceptsTab />}
    </div>
  );
}

export default Tabs;
