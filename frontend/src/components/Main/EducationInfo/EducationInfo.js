import React, { useState } from 'react';
import ExampleTask from './ExampleTask';
import './EducationInfo.css';
import '../TopicComponent.css';
import NorwegianInfo from './NorwegianInfo';
import SwedishInfo from './SwedishInfo';

import _1ptask from '../../../assets/images/example-tasks/1P example task.webp'
import _2ptask from '../../../assets/images//example-tasks/2P example task.webp'
import S1task from '../../../assets/images//example-tasks/S1 example task.webp'
import S2task from '../../../assets/images//example-tasks/S2 example task.webp'


function EducationInfo() {

  const [currentCountry,setCountry] = useState("Norway");
  
  const countryInfo = {
    'Norway': <NorwegianInfo />,
    'Sweden': <SwedishInfo />
  }

  return (
    <div className='education-info-container'>
    
      <div className='education-info-content'>
        <ul className='topics-list' id='education-country-selection'>
        {Object.keys(countryInfo).map((country)=>(
          <li className={currentCountry===country ? 'active' : ''} onClick={()=>setCountry(country)}>
            {country}
          </li>
        ))}
        </ul>
        {countryInfo[currentCountry]}
       </div>
       
       </div>
  );
}

export default EducationInfo;
