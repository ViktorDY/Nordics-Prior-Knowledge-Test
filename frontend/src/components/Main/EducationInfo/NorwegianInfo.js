import { React, useState } from 'react';
import _1ptask from '../../../assets/images/example-tasks/1P example task.webp'
import _2ptask from '../../../assets/images//example-tasks/2P example task.webp'
import S1task from '../../../assets/images//example-tasks/S1 example task.webp'
import S2task from '../../../assets/images//example-tasks/S2 example task.webp'

import _1t_task from '../../../assets/images//example-tasks/1t example task.png'
import R1task from '../../../assets/images//example-tasks/R1 example task.png'
import './EducationInfo.css'
import ExampleTask from './ExampleTask';

const NorwegianInfo = () => {
    const [currentSubject, setCurrentSubject] = useState(null);
    const [modalOpen, setModalOpen] = useState(false);
    
    const showModal = () => {
      setModalOpen(true);
    };
  
    const closeModal = () => {
      setModalOpen(false);
    };
  

    const subjects = [
        { name: '1P exam 2024', img: _1ptask },
        { name: '2P exam 2024', img: _2ptask },
        { name: '1T exam 2024', img: _1t_task },
        { name: 'S1 exam 2024', img: S1task },
        { name: 'S2 exam 2024', img: S2task },
        { name: 'R1 exam 2024', img: R1task },
        { name: 'R2 exam 2024', img: S2task }
      ];

    const firstColumnSubjects = subjects.slice(0, 4);
    const secondColumnSubjects = subjects.slice(4);
    return (
        <div>
          
        <h3>What is taught in elementary and high school in Norway?</h3>
        <p>
          Algorithmic thinking and programming are now part of the curriculum as early as 2nd grade, continuing through to high school:
        </p>
        <div className="education-grade-list">
          <ul className="left-column">
          <li><strong>🧩 2nd Grade:</strong> Play and Games - Create and follow rules, exploring basic steps and sequences</li>
            <li><strong>🔄 4th Grade:</strong> Foundations of Algorithms - Use variables, conditions, and loops to create simple algorithms</li>
            <li><strong>🖥️ 5th Grade:</strong> Programming Basics - Implement algorithms with programming tools, exploring variables, conditions, and loops</li>
            <li><strong>🔬 8th Grade:</strong> Testing and Optimization - Develop, test, and improve algorithms through programming</li>
            <li><strong>🎲 9th Grade:</strong> Probability and Simulations - Use programming to simulate outcomes and calculate probabilities</li>
            <li><strong>📐 10th Grade:</strong> Math Exploration - Apply programming to explore mathematical properties and relationships</li>
          </ul>
          
          <ul className="right-column">
            
            <li><strong>🔢 High School Math (1P, 2P,1T, S1, S2, R2):<br /> 1T:</strong> Problem Solving - Use algorithmic thinking, strategies, and programming tools to solve complex problems</li>
            <li><strong>S2 & R2:</strong> Recursive Algorithms - Investigate and present recursive relationships with programming</li>
            <li>Explore programming tasks from previous exams (<a href='https://www.matematikk.net/side/Eksamensoppgaver'
                    target="_blank" 
                    rel="noopener noreferrer">
                    click</a> for more exam info):</li>
            <div className="task-list">
              <ul>
                {firstColumnSubjects.map((subject) => (
                  <li
                    key={subject.name}
                    onClick={() => {
                      setCurrentSubject(subject);
                      showModal(); // Trigger the modal
                    }}
                  >
                    {subject.name}
                  </li>
                ))}
              </ul>
              <ul>
                {secondColumnSubjects.map((subject) => (
                  <li
                    key={subject.name}
                    onClick={() => {
                      setCurrentSubject(subject);
                      showModal(); // Trigger the modal
                    }}
                  >
                    {subject.name}
                  </li>
                ))}
              </ul>
            </div>
          </ul>
        </div>
        {/* Pass modal control */}
        <ExampleTask imgSrc={currentSubject?.img} open={modalOpen} onClose={closeModal} />
          </div>

    );
}

export default NorwegianInfo;